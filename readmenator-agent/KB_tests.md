# Subsystem: tests

## tests/bdd.py
- Doc: Minimal stdlib BDD runner: Gherkin features + regex step registry.
- Layer: testing
- Language: py
- Symbols:
  - `step` (function, line 26) `def step(pattern)`
  - `find_step` (function, line 34) `def find_step(text)`
  - `_payload` (function, line 45) `def _payload(n)`
  - `_pack` (function, line 51) `def _pack(mode)`
  - `_pack_nokey` (function, line 56) `def _pack_nokey(mode)`
  - `_unpack_same` (function, line 65) `def _unpack_same()`
  - `_pack_failed` (function, line 70) `def _pack_failed()`
  - `_valid_frame` (function, line 76) `def _valid_frame()`
  - `_truncate` (function, line 81) `def _truncate(n)`
  - `_unpack_fails` (function, line 86) `def _unpack_fails()`
  - `_gen_canary` (function, line 95) `def _gen_canary(scenario, profile)`
  - `_canary_ok` (function, line 100) `def _canary_ok()`
  - `_candidate` (function, line 105) `def _candidate(value)`
  - `_canary_rejected` (function, line 110) `def _canary_rejected()`
  - `_toolchain` (function, line 115) `def _toolchain()`
  - `_core` (function, line 121) `def _core()`
  - `_unknown_opt` (function, line 127) `def _unknown_opt()`
  - `run_feature` (function, line 139) `def run_feature(path)`
  - `main` (function, line 187) `def main()`
  - `deco` (function, line 27) `def deco(fn)`
  - `flush` (function, line 145) `def flush()`
- Depends on: `ww/__init__.py`

## tests/mutation.py
- Doc: Mutation testing: a mutant that survives means the tests are weak.
- Layer: testing
- Language: py
- Symbols:
  - `clear_pycache` (function, line 70) `def clear_pycache()`
  - `run` (function, line 78) `def run(cmd)`
  - `main` (function, line 84) `def main()`

## tests/run_all.sh
- Layer: testing
- Language: sh

## tests/spec_check.py
- Doc: SDD checks: the specs in docs/ and the schema must match the implementation.
- Layer: testing
- Language: py
- Symbols:
  - `check` (function, line 20) `def check(name, cond, detail)`
  - `main` (function, line 26) `def main()`
- Depends on: `ww/__init__.py`, `ww/runner.py`

## tests/t_ww.py
- Doc: T1-T6 regression harness for the oracle truth layer.
- Layer: testing
- Language: py
- Symbols:
  - `write_exe` (function, line 75) `def write_exe(path, text)`
  - `build_fixtures` (function, line 80) `def build_fixtures(work)`
  - `Harness` (class, line 117) `class Harness`
  - `main` (function, line 303) `def main()`
  - `__init__` (method, line 118) `def __init__(self)`
  - `cleanup` (method, line 123) `def cleanup(self)`
  - `run` (method, line 126) `def run(self, tag, profile, c_mode, source, cvm, fake_cvm, bof)`
  - `check` (method, line 173) `def check(self, name, cond, detail)`
  - `t1_gate_lost` (method, line 176) `def t1_gate_lost(self)`
  - `t2_regions` (method, line 185) `def t2_regions(self)`
  - `t3_json_escape` (method, line 190) `def t3_json_escape(self)`
  - `t4_et_exec_reflect` (method, line 203) `def t4_et_exec_reflect(self)`
  - `t5_rw_to_rx` (method, line 214) `def t5_rw_to_rx(self)`
  - `t6_canary_scan` (method, line 223) `def t6_canary_scan(self)`
  - `t7_bof_gate_phase` (method, line 233) `def t7_bof_gate_phase(self)`
  - `t8_bof_data_write` (method, line 246) `def t8_bof_data_write(self)`
  - `t9_canary_contract` (method, line 255) `def t9_canary_contract(self)`
  - `t10_sample_mode` (method, line 269) `def t10_sample_mode(self)`
  - `report` (method, line 294) `def report(self)`

## tests/test_c_beacon.py
- Layer: testing
- Language: py
- Symbols:
  - `CBeaconTests` (class, line 15) `class CBeaconTests(TestCase)`
  - `setUp` (method, line 16) `def setUp(self)`
  - `_run` (method, line 26) `def _run(self, command, extra)`
  - `test_id_roundtrip` (method, line 52) `def test_id_roundtrip(self)`
  - `test_execute_compiles_in_memory` (method, line 59) `def test_execute_compiles_in_memory(self)`
  - `test_module_resident_across_commands` (method, line 72) `def test_module_resident_across_commands(self)`

## tests/test_canary.py
- Layer: testing
- Language: py
- Symbols:
  - `CanaryTests` (class, line 12) `class CanaryTests(TestCase)`
  - `test_contract_shape` (method, line 13) `def test_contract_shape(self)`
  - `test_rejects_non_contract` (method, line 18) `def test_rejects_non_contract(self)`
  - `test_extract` (method, line 22) `def test_extract(self)`
  - `test_unique_nonce` (method, line 27) `def test_unique_nonce(self)`
  - `test_extra_segment_rejected` (method, line 32) `def test_extra_segment_rejected(self)`
  - `test_c_and_python_agree` (method, line 35) `def test_c_and_python_agree(self)`

## tests/test_collector.py
- Layer: testing
- Language: py
- Symbols:
  - `CollectorTests` (class, line 20) `class CollectorTests(TestCase)`
  - `test_parse_strace_events` (method, line 21) `def test_parse_strace_events(self)`
  - `test_openat_outside_run_dir_is_ignored` (method, line 35) `def test_openat_outside_run_dir_is_ignored(self)`
  - `test_backed_from_fd` (method, line 40) `def test_backed_from_fd(self)`
- Depends on: `ww/__init__.py`

## tests/test_host.py
- Layer: testing
- Language: py
- Symbols:
  - `ResidentModuleTests` (class, line 26) `class ResidentModuleTests(TestCase)`
  - `test_compile_from_wwt1_and_resident_state` (method, line 27) `def test_compile_from_wwt1_and_resident_state(self)`
- Depends on: `ww/hostctl.py`

## tests/test_lazyc2_link.py
- Layer: testing
- Language: py
- Symbols:
  - `LazyC2LinkTests` (class, line 13) `class LazyC2LinkTests(TestCase)`
  - `MockLazyC2ServerTests` (class, line 48) `class MockLazyC2ServerTests(TestCase)`
  - `test_envelope_roundtrip` (method, line 14) `def test_envelope_roundtrip(self)`
  - `test_envelope_matches_lazyc2_wire_format` (method, line 20) `def test_envelope_matches_lazyc2_wire_format(self)`
  - `test_key_loading` (method, line 36) `def test_key_loading(self)`
  - `test_report_reaches_lazyc2_wire_protocol` (method, line 49) `def test_report_reaches_lazyc2_wire_protocol(self)`
  - `Handler` (class, line 57) `class Handler(BaseHTTPRequestHandler)`
  - `do_POST` (method, line 58) `def do_POST(self)`
  - `log_message` (method, line 66) `def log_message(self)`
- Depends on: `ww/__init__.py`

## tests/test_manifest.py
- Layer: testing
- Language: py
- Symbols:
  - `ManifestTests` (class, line 25) `class ManifestTests(TestCase)`
  - `test_minimal_manifest_valid` (method, line 26) `def test_minimal_manifest_valid(self)`
  - `test_rejects_bad_profile` (method, line 29) `def test_rejects_bad_profile(self)`
  - `test_rejects_missing_fields` (method, line 33) `def test_rejects_missing_fields(self)`
  - `test_merkle_root_is_order_independent` (method, line 37) `def test_merkle_root_is_order_independent(self)`
  - `test_pack_binding_detects_tamper` (method, line 42) `def test_pack_binding_detects_tamper(self)`
  - `test_sign_verify_when_available` (method, line 59) `def test_sign_verify_when_available(self)`
- Depends on: `ww/__init__.py`

## tests/test_native_beacon.py
- Doc: Native C beacon end-to-end against the C mock lazyc2 server.
- Layer: testing
- Language: py
- Symbols:
  - `_free_port` (function, line 15) `def _free_port()`
  - `_server` (function, line 21) `def _server(port, key_hex)`
  - `NativeBeaconTests` (class, line 36) `class NativeBeaconTests(TestCase)`
  - `setUp` (method, line 37) `def setUp(self)`
  - `_beacon` (method, line 44) `def _beacon(self, port)`
  - `test_exit_command_reports_to_mock` (method, line 63) `def test_exit_command_reports_to_mock(self)`
  - `test_unknown_command_is_rejected` (method, line 76) `def test_unknown_command_is_rejected(self)`
  - `test_hmac_signed_poll` (method, line 87) `def test_hmac_signed_poll(self)`
  - `test_wrong_rat_key_is_visible` (method, line 97) `def test_wrong_rat_key_is_visible(self)`
  - `test_remote_payload_staged_in_memfd` (method, line 107) `def test_remote_payload_staged_in_memfd(self)`

## tests/test_report.py
- Layer: testing
- Language: py
- Symbols:
  - `ReportTests` (class, line 26) `class ReportTests(TestCase)`
  - `test_signals` (method, line 27) `def test_signals(self)`
  - `test_matrix_markdown` (method, line 37) `def test_matrix_markdown(self)`
- Depends on: `ww/__init__.py`

## tests/test_rules.py
- Layer: testing
- Language: py
- Symbols:
  - `RulePackTests` (class, line 12) `class RulePackTests(TestCase)`
  - `test_suricata_rules_have_real_magic` (method, line 13) `def test_suricata_rules_have_real_magic(self)`
  - `test_sigma_yaml_parses` (method, line 18) `def test_sigma_yaml_parses(self)`
  - `test_yara_compiles` (method, line 30) `def test_yara_compiles(self)`
  - `test_volatility_plugin_compiles` (method, line 38) `def test_volatility_plugin_compiles(self)`
  - `test_attack_layer_json` (method, line 43) `def test_attack_layer_json(self)`
  - `test_scenario_expected_detections_are_namespaced` (method, line 49) `def test_scenario_expected_detections_are_namespaced(self)`

## tests/test_runner.py
- Layer: testing
- Language: py
- Symbols:
  - `RunnerYamlTests` (class, line 25) `class RunnerYamlTests(TestCase)`
  - `test_fallback_parses_maps_sequences_and_block_scalars` (method, line 26) `def test_fallback_parses_maps_sequences_and_block_scalars(self)`
  - `test_fallback_fails_loudly_on_garbage` (method, line 36) `def test_fallback_fails_loudly_on_garbage(self)`
  - `test_fallback_agrees_with_loader_on_real_scenarios` (method, line 40) `def test_fallback_agrees_with_loader_on_real_scenarios(self)`
- Depends on: `ww/__init__.py`

## tests/test_tasking.py
- Layer: testing
- Language: py
- Symbols:
  - `TaskingTests` (class, line 17) `class TaskingTests(TestCase)`
  - `test_lzss_roundtrip` (method, line 18) `def test_lzss_roundtrip(self)`
  - `test_frame_roundtrip_all_modes` (method, line 24) `def test_frame_roundtrip_all_modes(self)`
  - `test_aes_requires_key` (method, line 32) `def test_aes_requires_key(self)`
  - `test_bad_magic` (method, line 36) `def test_bad_magic(self)`
  - `test_truncated` (method, line 40) `def test_truncated(self)`
  - `test_c_interop_when_built` (method, line 45) `def test_c_interop_when_built(self)`
  - `test_c_unpack_interop_when_built` (method, line 57) `def test_c_unpack_interop_when_built(self)`
  - `test_c_rejects_orig_zero_with_payload` (method, line 77) `def test_c_rejects_orig_zero_with_payload(self)`
  - `test_lying_orig_rejected` (method, line 90) `def test_lying_orig_rejected(self)`
- Depends on: `ww/__init__.py`

## tests/test_validate.py
- Layer: testing
- Language: py
- Symbols:
  - `_yaml_available` (function, line 13) `def _yaml_available()`
  - `BenignSemanticsTests` (class, line 21) `class BenignSemanticsTests(TestCase)`
  - `test_sigma_fp_on_benign_profile_is_not_a_failure` (method, line 22) `def test_sigma_fp_on_benign_profile_is_not_a_failure(self)`
  - `test_expectations_cross_check_warns_without_signal` (method, line 39) `def test_expectations_cross_check_warns_without_signal(self)`
  - `test_expectations_cross_check_passes_when_supported` (method, line 57) `def test_expectations_cross_check_passes_when_supported(self)`
  - `test_precision_reported_with_and_without_known_fp` (method, line 72) `def test_precision_reported_with_and_without_known_fp(self)`
- Depends on: `ww/__init__.py`
