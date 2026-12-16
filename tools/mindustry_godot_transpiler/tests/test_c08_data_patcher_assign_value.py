import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherAssignValueProof.gd'

PROOF_KEYS = ['assign_direct_sets', 'assign_direct_modify_prev', 'assign_json_read_sets', 'assign_json_read_throw_warns_pops', 'assign_unlockable_new_content_warns', 'assign_manual_children_metadata', 'assign_manual_skips_null_name', 'assign_getter_throw_propagates']

EXPECTED_EXPRS = ['    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', '        Object prevValue = getter.get();', '                        warn("New content must not be instantiated: @", jsv);', '                    parser.listeners.add((type, jsonData, result) -> created(result));', '            warn("Failed to assign @.@ = @: @", object, field, value, Strings.getStackTrace(e));']

INPUT_SYMBOLS = ['source_data_patcher_assign_value_state_input.object_name', 'source_data_patcher_assign_value_state_input.field', 'source_data_patcher_assign_value_state_input.metadata', 'source_data_patcher_assign_value_state_input.prev_value', 'source_data_patcher_assign_value_state_input.getter_value', 'source_data_patcher_assign_value_state_input.getter_throws', 'source_data_patcher_assign_value_state_input.value', 'source_data_patcher_assign_value_state_input.modify', 'source_data_patcher_assign_value_state_input.modified_field_throws', 'source_data_patcher_assign_value_state_input.read_value', 'source_data_patcher_assign_value_state_input.read_throws', 'source_data_patcher_assign_value_state_input.child_fields', 'source_data_patcher_assign_value_state_input.prev_class_name', 'source_data_patcher_assign_value_state_input.prev_superclass_name', 'source_data_patcher_assign_value_state_input.prev_is_anonymous', 'source_data_patcher_assign_value_state_input.stack_trace', 'source_data_patcher_assign_value_state_result.ops', 'source_data_patcher_assign_value_state_result.warnings', 'source_data_patcher_assign_value_state_result.error', 'source_data_patcher_assign_value_state_result.returned_early']


class C08DataPatcherAssignValueTests(unittest.TestCase):
    def test_c08_data_patcher_assign_value_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean)', ledger['N2809']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2809']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_assign_value_state', ledger['N2809']['godot_owner'])
        self.assertIn('/root/C08DataPatcherAssignValueProof', ledger['N2809']['runtime_proof'])
        for name in ['test_c08_data_patcher_assign_value_registration', 'test_all_c08_data_patcher_assign_value_input_evidence_is_exact', 'test_data_patcher_assign_value_state', 'test_reference_graph_and_actual_c08_data_patcher_assign_value']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2809']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_assign_value_state'))
        self.assertTrue(ledger['N2809']['deferred_exprs'])

    def test_all_c08_data_patcher_assign_value_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_assign_value_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2809']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_assign_value_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_created_state('), state_text.index('static func source_data_patcher_assign_value_state('))
        self.assertLess(state_text.index('static func source_data_patcher_assign_value_state('), state_text.index('static func source_data_patcher_resolve_state('))
        self.assertIn('static func source_data_patcher_assign_value_state(object_name: String, field: String, metadata: Variant, prev_value: Variant, getter_value: Variant, getter_throws: Variant, value: Dictionary, modify: bool, modified_field_throws: Variant, read_value: Variant, read_throws: Variant, child_fields: Dictionary, prev_class_name: String, prev_superclass_name: String, prev_is_anonymous: bool, stack_trace: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_assign_value(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherAssignValueProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_ASSIGN_VALUE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
