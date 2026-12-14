"""Scenario runner: tasking -> launcher -> collector -> signed oracle manifest."""

from __future__ import annotations

import datetime as dt
import json
import os
import platform
import secrets
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from oracle import canary as canary_mod

from . import collector, manifest as manifest_mod, tasking

ROOT = Path(__file__).resolve().parent.parent
LAUNCHER = ROOT / "build" / "bin" / "ww_launch"
BIN = ROOT / "build" / "bin"

PROFILE_KINDS = {
    ("A", "exec"): "cvm-interp",
    ("B", "exec"): "cvm-jit",
    ("C", "exec"): "elf-exec",
    ("C", "reflect"): "elf-reflect",
}


@dataclass
class Scenario:
    id: str
    name: str
    payload: Path
    profiles: list[str] = field(default_factory=lambda: ["A", "B", "C"])
    c_modes: list[str] = field(default_factory=lambda: ["exec", "reflect"])
    tasking_mode: str = "lzss"
    expected_exit: int = 0
    expected_detections: dict[str, list[str]] = field(default_factory=dict)
    description: str = ""
    kind: str = "compile"
    driver: Path | None = None
    sample_ms: int = 1000
    dir: Path | None = None


def _simple_yaml(text: str) -> dict[str, Any]:
    """Tiny YAML subset loader for scenario.yaml; prefers PyYAML when installed."""
    try:
        import yaml

        return yaml.safe_load(text) or {}
    except ImportError:
        return _fallback_yaml(text)


def _fallback_yaml(text: str) -> dict[str, Any]:
    """Indentation parser: nested maps, block sequences, inline lists, block scalars."""
    entries: list[tuple[int, str]] = []
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        entries.append((len(line) - len(line.lstrip(" ")), line.strip()))

    def parse_block(i: int, indent: int) -> tuple[Any, int]:
        if entries[i][1].startswith("- "):
            seq: list[Any] = []
            while i < len(entries) and entries[i][0] == indent and entries[i][1].startswith("- "):
                seq.append(_scalar(entries[i][1][2:].strip()))
                i += 1
            return seq, i
        mapping: dict[str, Any] = {}
        while i < len(entries) and entries[i][0] == indent and not entries[i][1].startswith("- "):
            head = entries[i][1]
            key, sep, rest = head.partition(":")
            if not sep:
                raise ValueError(f"scenario.yaml: cannot parse line: {head!r}")
            key, rest = key.strip(), rest.strip()
            i += 1
            if rest in (">", ">-", "|", "|-"):
                chunk: list[str] = []
                while i < len(entries) and entries[i][0] > indent:
                    chunk.append(entries[i][1])
                    i += 1
                joiner = " " if rest.startswith(">") else "\n"
                value = joiner.join(chunk)
                mapping[key] = value if rest.endswith("-") else value + "\n"
            elif rest:
                mapping[key] = _scalar(rest)
            elif i < len(entries) and entries[i][0] > indent:
                mapping[key], i = parse_block(i, entries[i][0])
            else:
                mapping[key] = {}
        return mapping, i

    if not entries:
        return {}
    data, i = parse_block(0, entries[0][0])
    if i != len(entries):
        raise ValueError(f"scenario.yaml: cannot parse line: {entries[i][1]!r}")
    return data if isinstance(data, dict) else {}


def _scalar(v: str) -> Any:
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()]
    if v in ("true", "false"):
        return v == "true"
    try:
        return int(v)
    except ValueError:
        return v.strip("'\"")


def load_scenario(path: str | Path) -> Scenario:
    p = Path(path)
    if p.is_dir():
        p = p / "scenario.yaml"
    data = _simple_yaml(p.read_text())
    return Scenario(
        id=str(data.get("id", p.parent.name)),
        name=str(data.get("name", "")),
        description=str(data.get("description", "")),
        payload=(p.parent / str(data.get("payload", "payload.c"))).resolve(),
        profiles=list(data.get("profiles") or ["A", "B", "C"]),
        c_modes=list(data.get("c_modes") or ["exec", "reflect"]),
        tasking_mode=str(data.get("tasking_mode", "lzss")),
        expected_exit=int(data.get("expected_exit", 0)),
        expected_detections={str(k): list(v) for k, v in (data.get("expected_detections") or {}).items()},
        kind=str(data.get("kind", "compile")),
        driver=(p.parent / str(data["driver"])).resolve() if data.get("driver") else None,
        sample_ms=int(data.get("sample_ms", 1000)),
        dir=p.parent,
    )


def profile_label(profile: str, c_mode: str) -> str:
    return f"{profile}-{c_mode}" if profile == "C" else profile


def load_key(path: Path | None) -> bytes | None:
    if path is None or not Path(path).exists():
        return None
    data = Path(path).read_bytes()
    if len(data) == 32:
        return data
    return bytes.fromhex(data.decode().strip())


def run_profile(
    scenario: Scenario,
    profile: str,
    c_mode: str,
    outdir: Path,
    tasking_mode: str,
    key: bytes | None,
    sign_key: Path | None,
    capture: bool = False,
    lazyc2_url: str | None = None,
    lazyc2_key: Path | None = None,
) -> Path:
    label = profile_label(profile, c_mode)
    outdir = Path(outdir) / label
    outdir.mkdir(parents=True, exist_ok=True)
    seg = label.upper().replace("-", "")
    nonce = secrets.token_hex(4)
    canary = canary_mod.new_canary(scenario.id, seg, nonce)
    template = scenario.payload.read_text()
    source = (
        template.replace("@CANARY@", canary)
        .replace("@SCENARIO@", scenario.id.upper())
        .replace("@PROFILE@", seg)
        .replace("@NONCE@", nonce)
    )
    source_path = outdir / "payload.c"
    source_path.write_text(source)
    mode = tasking.MODE_NAMES[tasking_mode]
    tasking_path = outdir / "tasking.bin"
    tasking_path.write_bytes(tasking.pack(source.encode(), mode, key))
    events_path = outdir / "launcher_events.jsonl"
    dump_dir = outdir / "dump"
    cmd = [
        str(LAUNCHER),
        "--tasking", str(tasking_path),
        "--minigcc", str(BIN / "minigcc"),
        "--ld", str(BIN / "ld"),
        "--cvm", str(BIN / "cvm"),
        "--profile", profile,
        "--c-mode", c_mode,
        "--events", str(events_path),
        "--dump-dir", str(dump_dir),
    ]
    if key is not None:
        key_path = outdir / "wwt1.key"
        key_path.write_bytes(key)
        cmd += ["--key", str(key_path)]
    started = dt.datetime.now(dt.timezone.utc)
    result = collector.run(cmd, outdir, capture=capture)
    duration_ms = (dt.datetime.now(dt.timezone.utc) - started).total_seconds() * 1000
    events = result.merged()
    artifacts: dict[str, str | None] = {}
    for name in ("payload.c", "payload.s", "payload.cvm", "payload.elf"):
        p = dump_dir / name
        artifacts[name] = manifest_mod.sha256_file(p) if p.exists() else None
    hits: dict[str, list[dict]] = {}
    for ev in events:
        if ev.get("type") == "canary.hit":
            hits.setdefault(canary, []).append(
                {"where": ev.get("where", ""), "addr": ev.get("addr", ""), "perms": ev.get("perms", "")}
            )
    canaries = [{"id": canary, "hits": hits.get(canary, [])}]
    expected = scenario.expected_detections.get(label, scenario.expected_detections.get(profile, []))
    run_id = f"{scenario.id}-{label}-{started.strftime('%Y%m%dT%H%M%SZ')}-{secrets.token_hex(3)}"
    man = {
        "schema": manifest_mod.SCHEMA_ID,
        "run_id": run_id,
        "scenario": scenario.id,
        "profile": profile,
        "profile_kind": PROFILE_KINDS[(profile, c_mode if profile == "C" else "exec")],
        "started_at": started.isoformat(),
        "duration_ms": round(duration_ms, 1),
        "host": {
            "hostname": platform.node(),
            "kernel": platform.release(),
            "arch": platform.machine(),
        },
        "tasking": {
            "frame": "WWT1",
            "mode": tasking_mode,
            "sha256": manifest_mod.sha256_file(tasking_path),
        },
        "artifacts": artifacts,
        "events": events,
        "canaries": canaries,
        "expected_detections": expected,
        "pack": manifest_mod.pack_binding(outdir),
    }
    man_path = manifest_mod.write(man, outdir / "manifest.json")
    if sign_key is not None:
        manifest_mod.sign(man_path, sign_key)
    if lazyc2_url:
        from .lazyc2_link import LazyC2Link

        link = LazyC2Link(lazyc2_url, client_id=f"ww-{scenario.id}-{label}", key_path=lazyc2_key)
        link.report_manifest(man_path, command=f"whitewraith:{scenario.id}:{label}")
    if result.exit_code != scenario.expected_exit:
        raise RuntimeError(
            f"{run_id}: expected exit {scenario.expected_exit}, got {result.exit_code} "
            f"(see {outdir}/strace.log)"
        )
    return man_path


def run_host_scenario(
    scenario: Scenario,
    outroot: Path,
    sign_key: Path | None,
    capture: bool = False,
    lazyc2_url: str | None = None,
    lazyc2_key: Path | None = None,
) -> Path:
    if scenario.driver is None:
        raise RuntimeError(f"{scenario.id}: host scenario without driver")
    stamp = dt.datetime.now().strftime("%Y%m%dT%H%M%S")
    outdir = Path(outroot) / scenario.id / stamp / "HOST"
    outdir.mkdir(parents=True, exist_ok=True)
    nonce = secrets.token_hex(4)
    canary = canary_mod.new_canary(scenario.id, "HOST", nonce)
    env = dict(os.environ)
    env.update({"WW_RUN_DIR": str(outdir), "WW_CANARY": canary, "PYTHONPATH": str(ROOT)})
    started = dt.datetime.now(dt.timezone.utc)
    result = collector.run([sys.executable, str(scenario.driver)], outdir, capture=capture, env=env)
    duration_ms = (dt.datetime.now(dt.timezone.utc) - started).total_seconds() * 1000
    events = result.merged()
    dump = outdir / "dump"
    artifacts: dict[str, str | None] = {}
    hits: list[dict] = []
    if dump.exists():
        for f in sorted(dump.iterdir()):
            if f.is_file():
                artifacts[f.name] = manifest_mod.sha256_file(f)
                if canary.encode() in f.read_bytes():
                    hits.append({"where": f"file:{f.name}", "addr": "", "perms": ""})
    expected = scenario.expected_detections.get("H", scenario.expected_detections.get("HOST", []))
    run_id = f"{scenario.id}-HOST-{started.strftime('%Y%m%dT%H%M%SZ')}-{nonce[:6]}"
    man = {
        "schema": manifest_mod.SCHEMA_ID,
        "run_id": run_id,
        "scenario": scenario.id,
        "profile": "H",
        "profile_kind": "host-multiproc",
        "started_at": started.isoformat(),
        "duration_ms": round(duration_ms, 1),
        "host": {
            "hostname": platform.node(),
            "kernel": platform.release(),
            "arch": platform.machine(),
        },
        "tasking": {"frame": "WWT1", "mode": "lzss"},
        "artifacts": artifacts,
        "events": events,
        "canaries": [{"id": canary, "hits": hits}],
        "expected_detections": expected,
        "pack": manifest_mod.pack_binding(outdir),
    }
    man_path = manifest_mod.write(man, outdir / "manifest.json")
    if sign_key is not None:
        manifest_mod.sign(man_path, sign_key)
    if lazyc2_url:
        from .lazyc2_link import LazyC2Link

        link = LazyC2Link(lazyc2_url, client_id=f"ww-{scenario.id}-HOST", key_path=lazyc2_key)
        link.report_manifest(man_path, command=f"whitewraith:{scenario.id}:HOST")
    if result.exit_code != scenario.expected_exit:
        raise RuntimeError(f"{run_id}: expected exit {scenario.expected_exit}, got {result.exit_code}")
    return man_path


def run_benign_scenario(
    scenario: Scenario,
    outroot: Path,
    sign_key: Path | None,
    capture: bool = False,
    sample_ms: int | None = None,
    lazyc2_url: str | None = None,
    lazyc2_key: Path | None = None,
) -> Path:
    """Sample a benign workload with the same sampler: a negative corpus for the rule pack."""
    if scenario.driver is None:
        raise RuntimeError(f"{scenario.id}: benign scenario without driver")
    stamp = dt.datetime.now().strftime("%Y%m%dT%H%M%S")
    outdir = Path(outroot) / scenario.id / stamp / "N"
    outdir.mkdir(parents=True, exist_ok=True)
    wrapper = outdir / "workload.sh"
    wrapper.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{scenario.driver}"\n')
    wrapper.chmod(0o755)
    events_path = outdir / "launcher_events.jsonl"
    dump_dir = outdir / "dump"
    cmd = [
        str(LAUNCHER),
        "--sample-exec", str(wrapper),
        "--sample-ms", str(sample_ms if sample_ms is not None else scenario.sample_ms),
        "--events", str(events_path),
        "--dump-dir", str(dump_dir),
    ]
    started = dt.datetime.now(dt.timezone.utc)
    result = collector.run(cmd, outdir, capture=capture)
    duration_ms = (dt.datetime.now(dt.timezone.utc) - started).total_seconds() * 1000
    events = result.merged()
    run_id = f"{scenario.id}-N-{started.strftime('%Y%m%dT%H%M%SZ')}-{secrets.token_hex(3)}"
    man = {
        "schema": manifest_mod.SCHEMA_ID,
        "run_id": run_id,
        "scenario": scenario.id,
        "profile": "N",
        "profile_kind": "benign-sample",
        "started_at": started.isoformat(),
        "duration_ms": round(duration_ms, 1),
        "host": {
            "hostname": platform.node(),
            "kernel": platform.release(),
            "arch": platform.machine(),
        },
        "artifacts": {},
        "events": events,
        "canaries": [],
        "expected_detections": scenario.expected_detections.get("N", []),
        "pack": manifest_mod.pack_binding(outdir),
    }
    man_path = manifest_mod.write(man, outdir / "manifest.json")
    if sign_key is not None:
        manifest_mod.sign(man_path, sign_key)
    if lazyc2_url:
        from .lazyc2_link import LazyC2Link

        link = LazyC2Link(lazyc2_url, client_id=f"ww-{scenario.id}-N", key_path=lazyc2_key)
        link.report_manifest(man_path, command=f"whitewraith:{scenario.id}:N")
    if result.exit_code != scenario.expected_exit:
        raise RuntimeError(
            f"{run_id}: expected exit {scenario.expected_exit}, got {result.exit_code}"
        )
    return man_path


def run_scenario(
    scenario: Scenario,
    outroot: Path,
    tasking_mode: str | None = None,
    key: bytes | None = None,
    sign_key: Path | None = None,
    profiles: list[str] | None = None,
    c_modes: list[str] | None = None,
    capture: bool = False,
    lazyc2_url: str | None = None,
    lazyc2_key: Path | None = None,
) -> list[Path]:
    if scenario.kind in ("host", "benign"):
        if scenario.kind == "host":
            m = run_host_scenario(scenario, outroot, sign_key, capture=capture, lazyc2_url=lazyc2_url, lazyc2_key=lazyc2_key)
        else:
            m = run_benign_scenario(scenario, outroot, sign_key, capture=capture, lazyc2_url=lazyc2_url, lazyc2_key=lazyc2_key)
        stamp = m.parent.parent.name
        (Path(outroot) / scenario.id / stamp / "manifests.txt").write_text(str(m) + "\n")
        return [m]
    mode = tasking_mode or scenario.tasking_mode
    stamp = dt.datetime.now().strftime("%Y%m%dT%H%M%S")
    outroot = Path(outroot) / scenario.id / stamp
    manifests: list[Path] = []
    for profile in profiles or scenario.profiles:
        modes = (c_modes or scenario.c_modes) if profile == "C" else ["exec"]
        for c_mode in modes:
            manifests.append(
                run_profile(
                    scenario,
                    profile,
                    c_mode,
                    outroot,
                    mode,
                    key,
                    sign_key,
                    capture=capture,
                    lazyc2_url=lazyc2_url,
                    lazyc2_key=lazyc2_key,
                )
            )
    (outroot / "manifests.txt").write_text("\n".join(str(m) for m in manifests) + "\n")
    return manifests


def latest_run(scenario_id: str, artifacts_root: Path) -> Path | None:
    base = Path(artifacts_root) / scenario_id
    if not base.exists():
        return None
    runs = sorted([p for p in base.iterdir() if p.is_dir()])
    return runs[-1] if runs else None


def manifests_in(run_dir: Path) -> list[Path]:
    return sorted(Path(run_dir).glob("*/manifest.json"))
