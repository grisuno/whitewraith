"""ww CLI: build, pack, run, validate, report, keygen, verify."""

from __future__ import annotations

import argparse
import json
import os
import secrets
import subprocess
import sys
from pathlib import Path

from . import collector, manifest as manifest_mod, report, runner, tasking, validate
from .lazyc2_link import LazyC2Link

ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS = ROOT / "artifacts"
KEYS = ARTIFACTS / "keys"


def _key(arg: str | None) -> Path | None:
    return Path(arg).expanduser() if arg else None


def _ensure_key(path: Path) -> bytes:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(secrets.token_bytes(32))
    data = path.read_bytes()
    return data if len(data) == 32 else bytes.fromhex(data.decode().strip())


def cmd_build(args: argparse.Namespace) -> int:
    rc = subprocess.run(["make", "-C", str(ROOT)]).returncode
    if rc == 0 and not args.no_tools:
        rc = subprocess.run(["make", "-C", str(ROOT), "tools"]).returncode
    return rc


def cmd_pack(args: argparse.Namespace) -> int:
    mode = tasking.MODE_NAMES[args.mode]
    key = _ensure_key(Path(args.key)) if mode != tasking.MODE_LZSS else None
    frame = tasking.pack(Path(args.infile).read_bytes(), mode, key)
    Path(args.out).write_bytes(frame)
    print(f"{args.out}: WWT1 mode={args.mode} len={len(frame)}")
    return 0


def cmd_keygen(args: argparse.Namespace) -> int:
    out = Path(args.dir)
    out.mkdir(parents=True, exist_ok=True)
    key = out / "wwt1.key"
    if not key.exists():
        key.write_bytes(secrets.token_bytes(32))
    if manifest_mod.have_ssh_keygen():
        paths = manifest_mod.keygen(out / "ww_ed25519")
        print(json.dumps({"wwt1_key": str(key)} | paths, indent=2))
    else:
        print(json.dumps({"wwt1_key": str(key), "signing": "ssh-keygen not found"}))
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    scenario = runner.load_scenario(args.scenario)
    mode = args.tasking_mode or scenario.tasking_mode
    key = None
    if mode != "lzss":
        key = _ensure_key(Path(args.key) if args.key else KEYS / "wwt1.key")
    sign_key = None
    if args.sign:
        if not manifest_mod.have_ssh_keygen():
            raise SystemExit("run: --sign needs ssh-keygen")
        paths = manifest_mod.keygen(Path(args.sign_key) if args.sign_key else KEYS / "ww_ed25519")
        sign_key = Path(paths["key"])
    manifests = runner.run_scenario(
        scenario,
        Path(args.root),
        tasking_mode=mode,
        key=key,
        sign_key=sign_key,
        profiles=args.profile or None,
        c_modes=args.c_mode or None,
        capture=args.capture,
        lazyc2_url=args.lazyc2_url,
        lazyc2_key=_key(args.lazyc2_key),
    )
    for m in manifests:
        print(m)
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    rep = validate.run_validation(
        run_dir=Path(args.run) if args.run else None,
        scenario_id=args.scenario,
        rules_dir=Path(args.rules),
    )
    if args.json:
        print(json.dumps({"results": [r.as_dict() for r in rep.results], "summary": rep.summary()}, indent=2))
    if args.markdown or not args.json:
        print(rep.to_markdown())
    return 1 if rep.failed() else 0


def cmd_report(args: argparse.Namespace) -> int:
    run_dir = Path(args.run) if args.run else runner.latest_run(args.scenario, ARTIFACTS)
    if run_dir is None:
        raise SystemExit("report: no runs found")
    m = report.matrix(run_dir)
    if args.json:
        print(json.dumps(m, indent=2))
    else:
        print(report.to_markdown(m))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    path = Path(args.manifest)
    sig_ok = manifest_mod.verify(path, Path(args.signers), identity=args.identity)
    print("signature valid" if sig_ok else "signature INVALID")
    man = json.loads(path.read_text())
    pack_errors = manifest_mod.verify_pack(man, path.parent)
    if pack_errors:
        print("pack INVALID: " + "; ".join(pack_errors))
    else:
        print("pack valid")
    return 0 if sig_ok and not pack_errors else 1


def cmd_collect(args: argparse.Namespace) -> int:
    cmd = args.cmd
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    res = collector.run(cmd, Path(args.outdir), capture=args.capture, iface=args.iface)
    print(json.dumps({"exit_code": res.exit_code, "events": len(res.merged())}, indent=2))
    return 0


def cmd_lazyc2(args: argparse.Namespace) -> int:
    link = LazyC2Link(args.url, args.client_id, key_path=_key(args.key), rat_key=args.rat_key)
    if args.manifest:
        print(link.report_manifest(Path(args.manifest), command=args.command).decode(errors="replace"))
    else:
        body = link.poll()
        print(body.decode(errors="replace") if body else "(no command)")
    return 0


def cmd_ratkey(args: argparse.Namespace) -> int:
    from .lazyc2_link import load_rat_key

    value = load_rat_key(f"@{Path(args.payload).expanduser()}")
    if not value:
        raise SystemExit("ratkey: could not resolve")
    print(value)
    return 0


def cmd_cbeacon(argv: list[str]) -> int:
    beacon_bin = ROOT / "build" / "bin" / "ww_beacon"
    if not beacon_bin.exists():
        raise SystemExit("cbeacon: build the C beacon first (make)")
    if "--rat-key" in argv:
        i = argv.index("--rat-key")
        if i + 1 < len(argv) and argv[i + 1].startswith("@"):
            from .lazyc2_link import load_rat_key

            value = load_rat_key(argv[i + 1])
            if not value:
                raise SystemExit("cbeacon: cannot resolve rat key")
            argv[i + 1] = value
    os.execv(str(beacon_bin), [str(beacon_bin)] + argv)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ww", description="WhiteWraith differential detection harness")
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="build the C core and toolchain")
    b.add_argument("--no-tools", action="store_true")
    b.set_defaults(fn=cmd_build)

    pk = sub.add_parser("pack", help="pack a WWT1 tasking frame")
    pk.add_argument("--in", dest="infile", required=True)
    pk.add_argument("--out", required=True)
    pk.add_argument("--mode", choices=list(tasking.MODE_NAMES), default="lzss")
    pk.add_argument("--key", default=str(KEYS / "wwt1.key"))
    pk.set_defaults(fn=cmd_pack)

    kg = sub.add_parser("keygen", help="generate WWT1 AES key and ssh-keygen signing key")
    kg.add_argument("--dir", default=str(KEYS))
    kg.set_defaults(fn=cmd_keygen)

    r = sub.add_parser("run", help="run a scenario through the collector")
    r.add_argument("--scenario", required=True)
    r.add_argument("--profile", nargs="*", choices=["A", "B", "C"])
    r.add_argument("--c-mode", nargs="*", choices=["exec", "reflect"])
    r.add_argument("--tasking-mode", choices=list(tasking.MODE_NAMES))
    r.add_argument("--key")
    r.add_argument("--sign", action="store_true")
    r.add_argument("--sign-key")
    r.add_argument("--capture", action="store_true")
    r.add_argument("--lazyc2-url")
    r.add_argument("--lazyc2-key")
    r.add_argument("--root", default=str(ARTIFACTS))
    r.set_defaults(fn=cmd_run)

    v = sub.add_parser("validate", help="validate the rule pack against manifests")
    v.add_argument("--scenario")
    v.add_argument("--run")
    v.add_argument("--rules", default=str(ROOT / "rules"))
    v.add_argument("--json", action="store_true")
    v.add_argument("--markdown", action="store_true")
    v.set_defaults(fn=cmd_validate)

    rp = sub.add_parser("report", help="differential coverage matrix")
    rp.add_argument("--scenario")
    rp.add_argument("--run")
    rp.add_argument("--json", action="store_true")
    rp.set_defaults(fn=cmd_report)

    vf = sub.add_parser("verify", help="verify a signed manifest")
    vf.add_argument("--manifest", required=True)
    vf.add_argument("--signers", required=True)
    vf.add_argument("--identity", default=manifest_mod.DEFAULT_IDENTITY)
    vf.set_defaults(fn=cmd_verify)

    c = sub.add_parser("collect", help="run any command under the collector")
    c.add_argument("--outdir", required=True)
    c.add_argument("--capture", action="store_true")
    c.add_argument("--iface", default="lo")
    c.add_argument("cmd", nargs=argparse.REMAINDER)
    c.set_defaults(fn=cmd_collect)

    rk = sub.add_parser("ratkey", help="print the unsealed lazyc2 rat key")
    rk.add_argument("--payload", default=str(Path.home() / "LazyOwn" / "payload.json"))
    rk.set_defaults(fn=cmd_ratkey)

    lz = sub.add_parser("lazyc2", help="talk to a lazyc2.py server")
    lz.add_argument("--url", required=True)
    lz.add_argument("--client-id", required=True)
    lz.add_argument("--key")
    lz.add_argument("--rat-key")
    lz.add_argument("--manifest")
    lz.add_argument("--command", default="whitewraith:oracle")
    lz.set_defaults(fn=cmd_lazyc2)
    return p


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "cbeacon":
        return cmd_cbeacon(argv[1:])
    args = build_parser().parse_args(argv)
    return int(args.fn(args))


if __name__ == "__main__":
    sys.exit(main())
