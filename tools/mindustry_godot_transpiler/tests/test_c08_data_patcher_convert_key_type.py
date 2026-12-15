import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherConvertKeyTypeProof.gd'

PROOF_KEYS = ['convert_result_passthrough', 'convert_ops_from_json', 'convert_arg_order_swapped', 'convert_type_name_kept', 'convert_string_kept', 'convert_null_result', 'convert_single_op', 'convert_identity']

EXPECTED_EXPRS = ['public class DataPatcher{', '    Object convertKeyType(String string, Class<?> type){', '        return parser.getJson().fromJson(type, string);', '    }']

INPUT_SYMBOLS = ['source_data_patcher_convert_key_type_state_input.string', 'source_data_patcher_convert_key_type_state_input.type_name', 'source_data_patcher_convert_key_type_state_input.converted', 'source_data_patcher_convert_key_type_state_result.result', 'source_data_patcher_convert_key_type_state_result.ops']


class C08DataPatcherConvertKeyTypeTests(unittest.TestCase):
    def test_c08_data_patcher_convert_key_type_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.convertKeyType(String, Class<?>)', ledger['N2789']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2789']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_convert_key_type_state', ledger['N2789']['godot_owner'])
        self.assertIn('/root/C08DataPatcherConvertKeyTypeProof', ledger['N2789']['runtime_proof'])
        for name in ['test_c08_data_patcher_convert_key_type_registration', 'test_all_c08_data_patcher_convert_key_type_input_evidence_is_exact', 'test_data_patcher_convert_key_type_state', 'test_reference_graph_and_actual_c08_data_patcher_convert_key_type']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2789']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_convert_key_type_state'))
        self.assertTrue(ledger['N2789']['deferred_exprs'])

    def test_all_c08_data_patcher_convert_key_type_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_convert_key_type_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2789']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_convert_key_type_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_reset_state('), state_text.index('static func source_data_patcher_convert_key_type_state('))
        self.assertLess(state_text.index('static func source_data_patcher_convert_key_type_state('), state_text.index('static func source_data_patcher_warn_state('))
        self.assertIn('static func source_data_patcher_convert_key_type_state(string: String, type_name: String, converted: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_convert_key_type(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherConvertKeyTypeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_CONVERT_KEY_TYPE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
