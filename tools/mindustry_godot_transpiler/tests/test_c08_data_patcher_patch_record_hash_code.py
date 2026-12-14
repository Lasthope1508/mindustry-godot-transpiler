import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherPatchRecordHashCodeProof.gd'

PROOF_KEYS = ['patch_record_hash_code_basic', 'patch_record_hash_code_zero', 'patch_record_hash_code_negative', 'patch_record_hash_code_wrap_positive', 'patch_record_hash_code_wrap_negative', 'patch_record_hash_code_field_only', 'patch_record_hash_code_target_only', 'patch_record_hash_code_repeat_same']

EXPECTED_EXPRS = ['        public int hashCode(){', '            int result = target.hashCode();', '            result = 31 * result + field.hashCode();', '            return result;']

INPUT_SYMBOLS = ['source_data_patcher_patch_record_hash_code_state_input.target_hash', 'source_data_patcher_patch_record_hash_code_state_input.field_hash', 'source_data_patcher_patch_record_hash_code_state_result.hash_code']


class C08DataPatcherPatchRecordHashCodeTests(unittest.TestCase):
    def test_c08_data_patcher_patch_record_hash_code_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.PatchRecord.hashCode()', ledger['N2768']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2768']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_patch_record_hash_code_state', ledger['N2768']['godot_owner'])
        self.assertIn('/root/C08DataPatcherPatchRecordHashCodeProof', ledger['N2768']['runtime_proof'])
        for name in ['test_c08_data_patcher_patch_record_hash_code_registration', 'test_all_c08_data_patcher_patch_record_hash_code_input_evidence_is_exact', 'test_data_patcher_patch_record_hash_code_state', 'test_reference_graph_and_actual_c08_data_patcher_patch_record_hash_code']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2768']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_patch_record_hash_code_state'))
        self.assertTrue(ledger['N2768']['deferred_exprs'])

    def test_all_c08_data_patcher_patch_record_hash_code_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_patch_record_hash_code_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2768']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_patch_record_hash_code_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_patcher_patch_record_hash_code_state(', state)
        self.assertLess(state.index("static func source_data_patcher_patch_record_equals_state("), state.index("static func source_data_patcher_patch_record_hash_code_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_patch_record_hash_code(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherPatchRecordHashCodeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_PATCH_RECORD_HASH_CODE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
