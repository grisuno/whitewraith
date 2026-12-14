"""Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from . import manifest as manifest_mod
from . import runner

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "rules"


@dataclass
class RuleResult:
    engine: str
    rule: str
    profile: str
    expected: bool
    fired: bool
    status: str
    detail: str = ""

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Report:
    results: list[RuleResult] = field(default_factory=list)

    def add(self, r: RuleResult) -> None:
        self.results.append(r)

    def summary(self) -> dict[str, Any]:
        by_rule: dict[str, dict[str, Any]] = {}
        for r in self.results:
            key = f"{r.engine}:{r.rule}"
            agg = by_rule.setdefault(key, {"tp": 0, "fp": 0, "fn": 0, "skip": 0, "known_fp": 0})
            if r.status == "SKIP":
                agg["skip"] += 1
            elif r.status == "KNOWN-FP":
                agg["known_fp"] += 1
            elif r.fired and r.expected:
                agg["tp"] += 1
            elif r.fired and not r.expected:
                agg["fp"] += 1
            elif not r.fired and r.expected:
                agg["fn"] += 1
        for agg in by_rule.values():
            denom_p = agg["tp"] + agg["fp"]
            denom_all = agg["tp"] + agg["fp"] + agg["known_fp"]
            denom_r = agg["tp"] + agg["fn"]
            agg["precision"] = round(agg["tp"] / denom_p, 3) if denom_p else None
            agg["precision_incl_known_fp"] = (
                round(agg["tp"] / denom_all, 3) if denom_all else None
            )
            agg["recall"] = round(agg["tp"] / denom_r, 3) if denom_r else None
        return by_rule

    def failed(self) -> list[RuleResult]:
        return [r for r in self.results if r.status == "FAIL"]

    def to_markdown(self) -> str:
        lines = ["| engine | rule | profile | expected | fired | status | detail |", "|---|---|---|---|---|---|---|"]
        for r in self.results:
            lines.append(
                f"| {r.engine} | {r.rule} | {r.profile} | {r.expected} | {r.fired} | {r.status} | {r.detail} |"
            )
        summary = self.summary()
        lines += [
            "",
            "| rule | tp | fp | fn | skip | known_fp | precision | precision_incl_known_fp | recall |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for key, agg in sorted(summary.items()):
            lines.append(
                f"| {key} | {agg['tp']} | {agg['fp']} | {agg['fn']} | {agg['skip']} | {agg['known_fp']} | "
                f"{agg['precision']} | {agg['precision_incl_known_fp']} | {agg['recall']} |"
            )
        return "\n".join(lines) + "\n"


def _load_manifests(run_dir: Path | None, scenario_id: str | None) -> list[dict]:
    if run_dir is None:
        if not scenario_id:
            raise SystemExit("validate: pass --scenario or --run")
        run_dir = runner.latest_run(scenario_id, ROOT / "artifacts")
        if run_dir is None:
            raise SystemExit(f"validate: no runs for {scenario_id}")
    out = []
    for p in runner.manifests_in(run_dir):
        out.append(json.loads(p.read_text()) | {"_path": str(p), "_dir": str(p.parent)})
    return out


def _expected(man: dict, engine: str, rule: str) -> bool:
    return f"{engine}:{rule}" in man.get("expected_detections", [])


def validate_yara(manifests: list[dict], report: Report, rules_dir: Path) -> None:
    try:
        import yara
    except ImportError:
        for man in manifests:
            for f in sorted(rules_dir.glob("*.yar")):
                report.add(RuleResult("yara", f.stem, man["profile"], False, False, "SKIP", "yara-python missing"))
        return
    for f in sorted(rules_dir.glob("*.yar")):
        text = f.read_text()
        rule_names = re.findall(r"^\s*(?:private\s+)?rule\s+(\w+)", text, re.M)
        scope_m = re.search(r'scope\s*=\s*"(\w+)"', text)
        scope = scope_m.group(1) if scope_m else "any"
        try:
            compiled = yara.compile(filepath=str(f))
        except yara.SyntaxError as exc:
            for man in manifests:
                for rn in rule_names or [f.stem]:
                    report.add(RuleResult("yara", rn, man["profile"], False, False, "FAIL", f"syntax: {exc}"))
            continue
        known_fp = re.search(r'known_fp\s*=\s*"(\w+)"', text)
        known_fp = known_fp.group(1) if known_fp else None
        for man in manifests:
            dump = Path(man["_dir"]) / "dump"
            hits: dict[str, set[str]] = {}
            scanned = 0
            vdso_addrs = {
                e.get("addr")
                for e in man.get("events", [])
                if e.get("type") == "mem.region"
                and str(e.get("path", "")).startswith(("[vdso]", "[vsyscall]"))
            }
            if dump.exists():
                for target in sorted(dump.iterdir()):
                    if not target.is_file():
                        continue
                    is_mem = target.name.startswith("mem_")
                    if scope == "memory" and not is_mem:
                        continue
                    if scope == "artifact" and is_mem:
                        continue
                    scanned += 1
                    am = re.search(r"_((?:0x)?[0-9a-f]+)\.bin$", target.name)
                    addr = am.group(1) if am else ""
                    if addr and not addr.startswith("0x"):
                        addr = "0x" + addr
                    try:
                        for m in compiled.match(str(target)):
                            hits.setdefault(m.rule, set()).add(addr)
                    except yara.Error:
                        continue
            benign = man.get("profile") == "N"
            for rn in rule_names or [f.stem]:
                expected = _expected(man, "yara", rn)
                addrs = hits.get(rn, set())
                fired_payload = bool(addrs - vdso_addrs) if vdso_addrs else bool(addrs)
                fired = bool(addrs)
                if benign:
                    status = "FP" if fired_payload else ("KNOWN-FP" if fired and known_fp == "vdso" else "PASS")
                elif expected and fired_payload:
                    status = "PASS"
                elif not expected and fired_payload:
                    status = "FAIL"
                elif expected and not fired_payload:
                    status = "FAIL"
                elif fired and known_fp == "vdso":
                    status = "KNOWN-FP"
                else:
                    status = "PASS"
                detail = f"scope={scope} scanned={scanned}"
                if status == "KNOWN-FP":
                    detail += " documented [vdso] false positive"
                report.add(RuleResult("yara", rn, man["profile"], expected, fired, status, detail))


def _event_matches(ev: dict, selection: dict[str, Any]) -> bool:
    for raw_key, want in selection.items():
        if "|" in raw_key:
            key, mod = raw_key.split("|", 1)
        else:
            key, mod = raw_key, ""
        have = ev.get(key)
        if have is None:
            return False
        want_list = want if isinstance(want, list) else [want]
        ok = False
        for w in want_list:
            w = str(w)
            h = str(have)
            if mod == "contains":
                ok = ok or w.lower() in h.lower()
            elif mod == "startswith":
                ok = ok or h.lower().startswith(w.lower())
            elif mod == "endswith":
                ok = ok or h.lower().endswith(w.lower())
            elif mod == "re":
                ok = ok or re.search(w, h) is not None
            else:
                ok = ok or h.lower() == w.lower()
        if not ok:
            return False
    return True


def _normalized_events(man: dict) -> list[dict]:
    out = []
    for ev in man.get("events", []):
        t = ev.get("type")
        if t == "proc.exec":
            out.append(
                {
                    "category": "process_creation",
                    "Image": ev.get("path", ""),
                    "CommandLine": " ".join(ev.get("argv", [])),
                    "pid": ev.get("pid"),
                }
            )
        elif t == "net.flow":
            ft = ev.get("five_tuple", "")
            m = re.match(r"([\d.]+):(\d+)->([\d.]+):(\d+)/(tcp|udp)", ft)
            if m:
                out.append(
                    {
                        "category": "network_connection",
                        "SourceIp": m.group(1),
                        "SourcePort": int(m.group(2)),
                        "DestinationIp": m.group(3),
                        "DestinationPort": int(m.group(4)),
                        "Proto": m.group(5),
                    }
                )
        elif t in ("file.unlink", "file.open"):
            out.append({"category": "file_event", "TargetFilename": ev.get("path", "")})
        elif t == "memfd.create":
            out.append({"category": "memory", "EventType": "memfd_create", "Name": ev.get("name", "")})
        elif t == "mem.mprotect":
            out.append({"category": "memory", "EventType": "mprotect", "Prot": ev.get("prot", ""), "Addr": ev.get("addr")})
    return out


def validate_sigma(manifests: list[dict], report: Report, rules_dir: Path) -> None:
    try:
        import yaml
    except ImportError:
        for man in manifests:
            for f in sorted(rules_dir.glob("*.yml")):
                report.add(RuleResult("sigma", f.stem, man["profile"], False, False, "SKIP", "pyyaml missing"))
        return
    for f in sorted(rules_dir.glob("*.yml")):
        try:
            rule = yaml.safe_load(f.read_text())
        except Exception as exc:
            for man in manifests:
                report.add(RuleResult("sigma", f.stem, man["profile"], False, False, "FAIL", f"yaml: {exc}"))
            continue
        detection = rule.get("detection") or {}
        selections = {k: v for k, v in detection.items() if k != "condition" and isinstance(v, dict)}
        condition = str(detection.get("condition", "selection"))
        for man in manifests:
            events = _normalized_events(man)
            fired = False
            if "and not" in condition:
                pos, neg = [c.strip() for c in condition.split("and not")]
                pos_sel = selections.get(pos, {})
                neg_sel = selections.get(neg, {})
                fired = any(_event_matches(e, pos_sel) for e in events) and not any(
                    _event_matches(e, neg_sel) for e in events
                )
            else:
                sel = selections.get(condition.split()[0], {})
                fired = any(_event_matches(e, sel) for e in events)
            expected = _expected(man, "sigma", f.stem)
            if man.get("profile") == "N":
                status = "FP" if fired else "PASS"
            else:
                status = "PASS" if fired == expected else "FAIL"
            report.add(RuleResult("sigma", f.stem, man["profile"], expected, fired, status, str(rule.get("title", ""))[:100]))


def _suricata_content(rule_text: str) -> list[tuple[bytes, int | None]]:
    out: list[tuple[bytes, int | None]] = []
    for m in re.finditer(r'content:\s*"([^"]*)"\s*;\s*(?:depth:\s*(\d+)\s*;)?', rule_text):
        raw = m.group(1)
        depth = int(m.group(2)) if m.group(2) else None
        buf = bytearray()
        i = 0
        while i < len(raw):
            if raw[i] == "|":
                end = raw.index("|", i + 1)
                for hx in raw[i + 1 : end].split():
                    buf.append(int(hx, 16))
                i = end + 1
            elif raw[i] == "\\" and i + 1 < len(raw):
                buf.append(ord(raw[i + 1]))
                i += 2
            else:
                buf.append(ord(raw[i]))
                i += 1
        out.append((bytes(buf), depth))
    return out


def validate_suricata(manifests: list[dict], report: Report, rules_dir: Path) -> None:
    rules = []
    for f in sorted(rules_dir.glob("*.rules")):
        for line in f.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            msg = re.search(r'msg:\s*"([^"]*)"', line)
            sid = re.search(r"sid:\s*(\d+)", line)
            name = f"sid{sid.group(1)}" if sid else (msg.group(1) if msg else f.stem)
            rules.append((name, line, _suricata_content(line)))
    for man in manifests:
        payloads: list[bytes] = []
        tasking_file = Path(man["_dir"]) / "tasking.bin"
        if tasking_file.exists():
            payloads.append(tasking_file.read_bytes())
        pcap = Path(man["_dir"]) / "capture.pcap"
        if pcap.exists():
            payloads.append(pcap.read_bytes())
        for name, _line, contents in rules:
            fired = False
            for payload in payloads:
                if contents and all(
                    (c in payload[:depth] if depth is not None else c in payload) for c, depth in contents
                ):
                    fired = True
                    break
            expected = _expected(man, "suricata", name)
            if man.get("profile") == "N":
                status = "FP" if fired else "PASS"
            else:
                status = "PASS" if fired == expected else "FAIL"
            report.add(
                RuleResult(
                    "suricata",
                    name,
                    man["profile"],
                    expected,
                    fired,
                    status,
                    "content-level validation (suricata binary not installed)",
                )
            )


def validate_other(manifests: list[dict], report: Report, rules_dir: Path) -> None:
    checks = {
        "falco": (rules_dir / "falco", "*.yaml"),
        "zeek": (rules_dir / "zeek", "*.zeek"),
        "capa": (rules_dir / "capa", "*.yml"),
        "volatility": (rules_dir / "volatility", "*.py"),
    }
    for engine, (d, pattern) in checks.items():
        if not d.exists():
            continue
        for f in sorted(d.glob(pattern)):
            for man in manifests:
                expected = _expected(man, engine, f.stem)
                detail = "engine not installed: rule shipped, execution skipped"
                status = "SKIP"
                if engine == "volatility":
                    import py_compile

                    try:
                        py_compile.compile(str(f), doraise=True)
                        detail = "plugin compiles; volatility3 not installed"
                    except py_compile.PyCompileError as exc:
                        status = "FAIL"
                        detail = str(exc)[:160]
                report.add(RuleResult(engine, f.stem, man["profile"], expected, False, status, detail))


def validate_canary_contract(manifests: list[dict], report: Report) -> None:
    from oracle import canary as canary_mod

    for man in manifests:
        if man.get("profile") == "N":
            report.add(RuleResult("contract", "canary", man["profile"], False, False, "SKIP",
                                  "benign profile: no canary by design"))
            continue
        ok_shape = all(canary_mod.validate(c["id"]) for c in man.get("canaries", []))
        ok_hit = all(c.get("hits") for c in man.get("canaries", []))
        status = "PASS" if ok_shape and ok_hit else "FAIL"
        report.add(
            RuleResult(
                "contract",
                "canary",
                man["profile"],
                True,
                ok_hit,
                status,
                "shape ok, memory hit" if status == "PASS" else f"shape={ok_shape} hit={ok_hit}",
            )
        )


SIGNAL_RULES = {
    "canary_in_memory": ["yara:WW_Canary"],
    "cvm_magic": ["yara:WW_CVM_Module"],
    "elf_magic_non_vdso": ["yara:WW_InMemory_ELF", "yara:WW_InMemory_ELF_WW"],
    "memfd_exec_regions": ["sigma:ww_memfd_exec"],
    "exec_from_memfd": ["sigma:ww_memfd_exec"],
}


def validate_expectations(manifests: list[dict], report: Report) -> None:
    """Cross-check hand-authored expected_detections against measured signals."""
    from . import report as report_mod

    for man in manifests:
        if man.get("profile") in ("H", "N"):
            continue
        declared = set(man.get("expected_detections") or [])
        sig = report_mod.signals(man)
        derived: set[str] = set()
        for name, rules in SIGNAL_RULES.items():
            if sig.get(name):
                derived.update(rules)
        if man.get("tasking", {}).get("sha256"):
            derived.add("suricata:sid1000001")
        for ev in man.get("events", []):
            if ev.get("type") == "proc.exec" and "/proc/self/fd/" in (
                ev.get("path", "") + " " + " ".join(ev.get("argv", []))
            ):
                derived.add("sigma:ww_compile_on_victim")
        problems = [f"declared without signal: {d}" for d in sorted(declared - derived)]
        problems += [f"signal without declaration: {d}" for d in sorted(derived - declared)]
        if problems:
            report.add(RuleResult("contract", "expectations", man["profile"], True, False,
                                  "WARN", "; ".join(problems)[:200]))
        else:
            report.add(RuleResult("contract", "expectations", man["profile"], True, True,
                                  "PASS", "declared expectations match measured signals"))


def validate_pack(manifests: list[dict], report: Report) -> None:
    for man in manifests:
        errors = manifest_mod.verify_pack(man, Path(man["_dir"]))
        report.add(
            RuleResult(
                "contract",
                "pack-integrity",
                man["profile"],
                True,
                not errors,
                "PASS" if not errors else "FAIL",
                "; ".join(errors)[:160] or "all raw evidence hash-bound",
            )
        )


def validate_schema(manifests: list[dict], report: Report) -> None:
    for man in manifests:
        clean = {k: v for k, v in man.items() if not k.startswith("_")}
        errors = manifest_mod.validate(clean)
        report.add(
            RuleResult(
                "contract",
                "manifest-schema",
                man["profile"],
                True,
                not errors,
                "PASS" if not errors else "FAIL",
                "; ".join(errors)[:160],
            )
        )


def run_validation(
    run_dir: Path | None = None,
    scenario_id: str | None = None,
    rules_dir: Path = RULES,
) -> Report:
    manifests = _load_manifests(run_dir, scenario_id)
    report = Report()
    validate_schema(manifests, report)
    validate_pack(manifests, report)
    validate_canary_contract(manifests, report)
    validate_expectations(manifests, report)
    validate_yara(manifests, report, rules_dir / "yara")
    validate_sigma(manifests, report, rules_dir / "sigma")
    validate_suricata(manifests, report, rules_dir / "suricata")
    validate_other(manifests, report, rules_dir)
    return report
