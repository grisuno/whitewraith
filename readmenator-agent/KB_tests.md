# Subsystem: tests

## tests/run_all.sh
- Layer: testing
- Language: sh

## tests/t_ww.py
- Doc: T1-T6 regression harness for the oracle truth layer.
- Layer: testing
- Language: py
- Symbols:
  - `write_exe` (function, line 75) `def write_exe(path, text)`
  - `build_fixtures` (function, line 80) `def build_fixtures(work)`
  - `Harness` (class, line 117) `class Harness`
  - `main` (function, line 278) `def main()`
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
  - `report` (method, line 269) `def report(self)`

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
  - `CanaryTests` (class, line 11) `class CanaryTests(TestCase)`
  - `test_contract_shape` (method, line 12) `def test_contract_shape(self)`
  - `test_rejects_non_contract` (method, line 17) `def test_rejects_non_contract(self)`
  - `test_extract` (method, line 21) `def test_extract(self)`
  - `test_unique_nonce` (method, line 26) `def test_unique_nonce(self)`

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
  - `MockLazyC2ServerTests` (class, line 43) `class MockLazyC2ServerTests(TestCase)`
  - `test_envelope_roundtrip` (method, line 14) `def test_envelope_roundtrip(self)`
  - `test_envelope_matches_lazyc2_wire_format` (method, line 20) `def test_envelope_matches_lazyc2_wire_format(self)`
  - `test_key_loading` (method, line 31) `def test_key_loading(self)`
  - `test_report_reaches_lazyc2_wire_protocol` (method, line 44) `def test_report_reaches_lazyc2_wire_protocol(self)`
  - `Handler` (class, line 52) `class Handler(BaseHTTPRequestHandler)`
  - `do_POST` (method, line 53) `def do_POST(self)`
  - `log_message` (method, line 61) `def log_message(self)`
- Depends on: `ww/__init__.py`

## tests/test_manifest.py
- Layer: testing
- Language: py
- Symbols:
  - `ManifestTests` (class, line 25) `class ManifestTests(TestCase)`
  - `test_minimal_manifest_valid` (method, line 26) `def test_minimal_manifest_valid(self)`
  - `test_rejects_bad_profile` (method, line 29) `def test_rejects_bad_profile(self)`
  - `test_rejects_missing_fields` (method, line 33) `def test_rejects_missing_fields(self)`
  - `test_sign_verify_when_available` (method, line 37) `def test_sign_verify_when_available(self)`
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
- Depends on: `ww/__init__.py`
