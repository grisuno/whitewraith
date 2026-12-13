# Subsystem: ww

## ww/__init__.py
- Doc: WhiteWraith: differential-detection research harness.
- Layer: utility
- Language: py
- Imported by: `tests/bdd.py`, `tests/spec_check.py`, `tests/test_collector.py`, `tests/test_lazyc2_link.py`, `tests/test_manifest.py`, `tests/test_report.py`, `tests/test_tasking.py`

## ww/cli.py
- Doc: ww CLI: build, pack, run, validate, report, keygen, verify.
- Layer: utility
- Language: py
- Symbols:
  - `_key` (function, line 21) `def _key(arg)`
  - `_ensure_key` (function, line 25) `def _ensure_key(path)`
  - `cmd_build` (function, line 33) `def cmd_build(args)`
  - `cmd_pack` (function, line 40) `def cmd_pack(args)`
  - `cmd_keygen` (function, line 49) `def cmd_keygen(args)`
  - `cmd_run` (function, line 63) `def cmd_run(args)`
  - `cmd_validate` (function, line 92) `def cmd_validate(args)`
  - `cmd_report` (function, line 105) `def cmd_report(args)`
  - `cmd_verify` (function, line 117) `def cmd_verify(args)`
  - `cmd_collect` (function, line 123) `def cmd_collect(args)`
  - `cmd_lazyc2` (function, line 132) `def cmd_lazyc2(args)`
  - `cmd_ratkey` (function, line 142) `def cmd_ratkey(args)`
  - `cmd_cbeacon` (function, line 152) `def cmd_cbeacon(argv)`
  - `build_parser` (function, line 169) `def build_parser()`
  - `main` (function, line 244) `def main(argv)`
- Depends on: `ww/lazyc2_link.py`

## ww/collector.py
- Doc: Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap).
- Layer: utility
- Language: py
- Symbols:
  - `CollectResult` (class, line 28) `class CollectResult`
  - `_backed_from_fd` (function, line 42) `def _backed_from_fd(fd)`
  - `parse_strace` (function, line 53) `def parse_strace(text, t0_ns, run_dir)`
  - `_read_pcap` (function, line 132) `def _read_pcap(path)`
  - `run` (function, line 191) `def run(cmd, outdir, capture, iface, timeout, env)`
  - `merged` (method, line 37) `def merged(self)`

## ww/hostctl.py
- Doc: Resident CVM host client.
- Layer: utility
- Language: py
- Symbols:
  - `CvmHostError` (class, line 22) `class CvmHostError(RuntimeError)`
  - `CvmHost` (class, line 26) `class CvmHost`
  - `compile_cvm` (function, line 103) `def compile_cvm(source, pack, emit)`
  - `__init__` (method, line 29) `def __init__(self, binary)`
  - `start` (method, line 33) `def start(self)`
  - `_read` (method, line 47) `def _read(self)`
  - `request` (method, line 54) `def request(self, line)`
  - `load` (method, line 62) `def load(self, slot, data)`
  - `call` (method, line 65) `def call(self, slot, func, args)`
  - `drop` (method, line 69) `def drop(self, slot)`
  - `jit` (method, line 72) `def jit(self, slot, enabled)`
  - `list` (method, line 75) `def list(self)`
  - `stop` (method, line 89) `def stop(self)`
- Imported by: `tests/test_host.py`

## ww/lazyc2_link.py
- Doc: lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.
- Layer: utility
- Language: py
- Symbols:
  - `encrypt` (function, line 26) `def encrypt(data, key)`
  - `decrypt` (function, line 34) `def decrypt(body, key)`
  - `load_key` (function, line 43) `def load_key(path)`
  - `_is_sealed` (function, line 57) `def _is_sealed(value)`
  - `_load_payload_rat_key` (function, line 61) `def _load_payload_rat_key(path)`
  - `load_rat_key` (function, line 92) `def load_rat_key(spec)`
  - `_local_ips` (function, line 116) `def _local_ips()`
  - `LazyC2Link` (class, line 129) `class LazyC2Link`
  - `__init__` (method, line 130) `def __init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)`
  - `_request` (method, line 150) `def _request(self, path, body, method)`
  - `poll` (method, line 162) `def poll(self)`
  - `report` (method, line 172) `def report(self, command, output, extra)`
  - `report_manifest` (method, line 191) `def report_manifest(self, manifest_path, command)`
- Imported by: `ww/cli.py`, `ww/runner.py`

## ww/manifest.py
- Doc: Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519).
- Layer: utility
- Language: py
- Symbols:
  - `load_schema` (function, line 17) `def load_schema()`
  - `validate` (function, line 21) `def validate(manifest)`
  - `write` (function, line 31) `def write(manifest, path)`
  - `keygen` (function, line 40) `def keygen(key_path)`
  - `sign` (function, line 58) `def sign(path, key_path, namespace)`
  - `verify` (function, line 75) `def verify(path, allowed_signers, identity, namespace)`
  - `sha256_file` (function, line 99) `def sha256_file(path)`
  - `have_ssh_keygen` (function, line 109) `def have_ssh_keygen()`

## ww/report.py
- Doc: Differential coverage matrix across the three execution profiles.
- Layer: utility
- Language: py
- Symbols:
  - `_is_vdso` (function, line 24) `def _is_vdso(ev_by_addr, addr)`
  - `signals` (function, line 29) `def signals(man)`
  - `matrix` (function, line 79) `def matrix(run_dir)`
  - `to_markdown` (function, line 88) `def to_markdown(m)`

## ww/runner.py
- Doc: Scenario runner: tasking -> launcher -> collector -> signed oracle manifest.
- Layer: utility
- Language: py
- Symbols:
  - `Scenario` (class, line 33) `class Scenario`
  - `_simple_yaml` (function, line 48) `def _simple_yaml(text)`
  - `_scalar` (function, line 76) `def _scalar(v)`
  - `load_scenario` (function, line 88) `def load_scenario(path)`
  - `profile_label` (function, line 109) `def profile_label(profile, c_mode)`
  - `load_key` (function, line 113) `def load_key(path)`
  - `run_profile` (function, line 122) `def run_profile(scenario, profile, c_mode, outdir, tasking_mode, key, sign_key, capture, lazyc2_url, lazyc2_key)`
  - `run_host_scenario` (function, line 225) `def run_host_scenario(scenario, outroot, sign_key, capture, lazyc2_url, lazyc2_key)`
  - `run_scenario` (function, line 289) `def run_scenario(scenario, outroot, tasking_mode, key, sign_key, profiles, c_modes, capture, lazyc2_url, lazyc2_key)`
  - `latest_run` (function, line 331) `def latest_run(scenario_id, artifacts_root)`
  - `manifests_in` (function, line 339) `def manifests_in(run_dir)`
- Depends on: `ww/lazyc2_link.py`
- Imported by: `tests/spec_check.py`

## ww/tasking.py
- Doc: WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both.
- Layer: utility
- Language: py
- Symbols:
  - `_BitWriter` (class, line 30) `class _BitWriter`
  - `_BitReader` (class, line 52) `class _BitReader`
  - `lzss_encode` (function, line 75) `def lzss_encode(data)`
  - `lzss_decode` (function, line 130) `def lzss_decode(data, outlen)`
  - `_aes_cfb_encrypt` (function, line 165) `def _aes_cfb_encrypt(plain, key, iv)`
  - `_aes_cfb_decrypt` (function, line 172) `def _aes_cfb_decrypt(cipher, key, iv)`
  - `pack` (function, line 179) `def pack(data, mode, key)`
  - `unpack` (function, line 197) `def unpack(frame, key)`
  - `__init__` (method, line 31) `def __init__(self)`
  - `bit` (method, line 36) `def bit(self, one)`
  - `flush` (method, line 45) `def flush(self)`
  - `__init__` (method, line 53) `def __init__(self, data)`
  - `bits` (method, line 59) `def bits(self, n)`

## ww/validate.py
- Doc: Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips.
- Layer: utility
- Language: py
- Symbols:
  - `RuleResult` (class, line 19) `class RuleResult`
  - `Report` (class, line 33) `class Report`
  - `_load_manifests` (function, line 80) `def _load_manifests(run_dir, scenario_id)`
  - `_expected` (function, line 93) `def _expected(man, engine, rule)`
  - `validate_yara` (function, line 97) `def validate_yara(manifests, report, rules_dir)`
  - `_event_matches` (function, line 169) `def _event_matches(ev, selection)`
  - `_normalized_events` (function, line 198) `def _normalized_events(man)`
  - `validate_sigma` (function, line 234) `def validate_sigma(manifests, report, rules_dir)`
  - `_suricata_content` (function, line 270) `def _suricata_content(rule_text)`
  - `validate_suricata` (function, line 293) `def validate_suricata(manifests, report, rules_dir)`
  - `validate_other` (function, line 335) `def validate_other(manifests, report, rules_dir)`
  - `validate_canary_contract` (function, line 362) `def validate_canary_contract(manifests, report)`
  - `validate_schema` (function, line 382) `def validate_schema(manifests, report)`
  - `run_validation` (function, line 399) `def run_validation(run_dir, scenario_id, rules_dir)`
  - `as_dict` (method, line 28) `def as_dict(self)`
  - `add` (method, line 36) `def add(self, r)`
  - `summary` (method, line 39) `def summary(self)`
  - `failed` (method, line 61) `def failed(self)`
  - `to_markdown` (method, line 64) `def to_markdown(self)`
