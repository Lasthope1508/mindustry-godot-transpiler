import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherPatchRecordEqualsProof.gd'

PROOF_KEYS = ['patch_record_equals_identity_true', 'patch_record_equals_null_false', 'patch_record_equals_class_mismatch_false', 'patch_record_equals_same_target_field_true', 'patch_record_equals_value_ignored', 'patch_record_equals_target_mismatch_short_circuits', 'patch_record_equals_field_mismatch_false', 'patch_record_equals_null_target_throws']

EXPECTED_EXPRS = ['        public boolean equals(Object o){', '            if(this == o) return true;', '            if(o == null || getClass() != o.getClass()) return false;', '            PatchRecord that = (PatchRecord)o;', '            return target.equals(that.target) && field.equals(that.field);']

INPUT_SYMBOLS = ['source_data_patcher_patch_record_equals_state_input.self_record', 'source_data_patcher_patch_record_equals_state_input.other', 'source_data_patcher_patch_record_equals_state_result.equals', 'source_data_patcher_patch_record_equals_state_result.guard_evaluated', 'source_data_patcher_patch_record_equals_state_result.value_compared', 'source_data_patcher_patch_record_equals_state_result.throws']


class C08DataPatcherPatchRecordEqualsTests(unittest.TestCase):
    def test_c08_data_patcher_patch_record_equals_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.PatchRecord.equals(Object)', ledger['N2768']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2768']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_patch_record_equals_state', ledger['N2768']['godot_owner'])
        self.assertIn('/root/C08DataPatcherPatchRecordEqualsProof', ledger['N2768']['runtime_proof'])
        for name in ['test_c08_data_patcher_patch_record_equals_registration', 'test_all_c08_data_patcher_patch_record_equals_input_evidence_is_exact', 'test_data_patcher_patch_record_equals_state', 'test_reference_graph_and_actual_c08_data_patcher_patch_record_equals']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2768']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_patch_record_equals_state'))
        self.assertTrue(ledger['N2768']['deferred_exprs'])

    def test_all_c08_data_patcher_patch_record_equals_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_patch_record_equals_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2768']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_patch_record_equals_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_patcher_patch_record_equals_state(', state)
        self.assertLess(state.index("static func source_field_data_to_string_state("), state.index("static func source_data_patcher_patch_record_equals_state("))
        self.assertLess(state.index("static func source_data_patcher_patch_record_equals_state("), state.index("static func source_data_patcher_patch_record_hash_code_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_patch_record_equals(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherPatchRecordEqualsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_PATCH_RECORD_EQUALS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
