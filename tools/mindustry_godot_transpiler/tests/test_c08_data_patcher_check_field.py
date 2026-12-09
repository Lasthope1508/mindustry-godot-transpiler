import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherCheckFieldProof.gd'

PROOF_KEYS = ['check_field_field_flag', 'check_field_class_flag', 'check_field_neither', 'check_field_both', 'check_field_one_key_envelope', 'check_field_result_is_bool', 'check_field_deterministic', 'check_field_stateless_across_calls']

EXPECTED_EXPRS = ['    boolean checkField(Field field){', '        if(field.isAnnotationPresent(NoPatch.class) || field.getDeclaringClass().isAnnotationPresent(NoPatch.class)){', '            warn("Field \'@\' cannot be edited.", field);', '            return true;', '        return false;', 'public class DataPatcher{']


class C08DataPatcherCheckFieldTests(unittest.TestCase):
    def test_c08_data_patcher_check_field_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataPatcher.checkField(Field) (mod/DataPatcher.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'DataPatcher.checkField(Field)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_data_patcher_check_field_state_input.field_has_no_patch', 'source_data_patcher_check_field_state_input.declaring_class_has_no_patch', 'source_data_patcher_check_field_state_result.cannot_edit']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceDataPatcherState.source_data_patcher_check_field_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataPatcherCheckFieldProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_data_patcher_check_field_registration', 'test_all_c08_data_patcher_check_field_input_evidence_is_exact', 'test_data_patcher_check_field_state', 'test_reference_graph_and_actual_c08_data_patcher_check_field']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_data_patcher_check_field_state_input.field_has_no_patch', 'source_data_patcher_check_field_state_input.declaring_class_has_no_patch', 'source_data_patcher_check_field_state_result.cannot_edit']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_check_field_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_data_patcher_check_field_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_data_patcher_check_field_state_input.field_has_no_patch', 'source_data_patcher_check_field_state_input.declaring_class_has_no_patch', 'source_data_patcher_check_field_state_result.cannot_edit']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_check_field_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_check_field_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # DataPatcher.checkField(Field) (mod/DataPatcher.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_data_patcher_check_field_state(field_has_no_patch: bool, declaring_class_has_no_patch: bool) -> Dictionary:', state_text)
        self.assertIn('return {"cannot_edit": field_has_no_patch or declaring_class_has_no_patch}', state_text)
        self.assertLess(state_text.index('static func source_data_patcher_get_added_content_state'), state_text.index('static func source_data_patcher_check_field_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_check_field(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherCheckFieldProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_CHECK_FIELD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
