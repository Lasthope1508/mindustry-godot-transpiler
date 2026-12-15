import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherModifiedFieldProof.gd'

PROOF_KEYS = ['modified_meta_registers_reset', 'modified_duplicate_record_skips', 'modified_seq_index_reset', 'modified_array_index_reset', 'modified_missing_field_warns', 'modified_not_applied_early', 'modified_null_target_early', 'modified_bad_index_throws']

EXPECTED_EXPRS = ['public class DataPatcher{', '    void modifiedField(Object target, String field, Object value){', '        if(!applied || target == null) return;', '', '        var fields = parser.getJson().getFields(target.getClass());', '        var meta = fields.get(field);', '        if(meta != null){', '', '            var record = new PatchRecord(target, meta.field, value);', '            if(usedpatches.add(record)){', '                resetters.add(() -> {', '                    try{', '                        record.field.set(record.target, value);', '                    }catch(Exception e){', '                        throw new RuntimeException(e);', '                    }', '                });', '            }', '        }else if(target instanceof Seq<?> || target.getClass().isArray()){', '            int i = Integer.parseInt(field);', '            resetters.add(() -> {', '', '                if(target instanceof Seq seq){', '                    seq.set(i, value);', '                }else{', '                    Array.set(target, i, value);', '                }', '            });', '        }else{', '            warn("Missing field " + field + " for object " + target);', '        }', '    }']

INPUT_SYMBOLS = ['source_data_patcher_modified_field_state_input.applied', 'source_data_patcher_modified_field_state_input.target', 'source_data_patcher_modified_field_state_input.field', 'source_data_patcher_modified_field_state_input.value', 'source_data_patcher_modified_field_state_input.meta', 'source_data_patcher_modified_field_state_input.usedpatches_has_record', 'source_data_patcher_modified_field_state_input.target_is_seq', 'source_data_patcher_modified_field_state_input.target_is_array', 'source_data_patcher_modified_field_state_input.target_text', 'source_data_patcher_modified_field_state_result.ops', 'source_data_patcher_modified_field_state_result.warnings', 'source_data_patcher_modified_field_state_result.reset_registered', 'source_data_patcher_modified_field_state_result.throws']


class C08DataPatcherModifiedFieldTests(unittest.TestCase):
    def test_c08_data_patcher_modified_field_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.modifiedField(Object, String, Object)', ledger['N2789']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2789']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_modified_field_state', ledger['N2789']['godot_owner'])
        self.assertIn('/root/C08DataPatcherModifiedFieldProof', ledger['N2789']['runtime_proof'])
        for name in ['test_c08_data_patcher_modified_field_registration', 'test_all_c08_data_patcher_modified_field_input_evidence_is_exact', 'test_data_patcher_modified_field_state', 'test_reference_graph_and_actual_c08_data_patcher_modified_field']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2789']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_modified_field_state'))
        self.assertTrue(ledger['N2789']['deferred_exprs'])

    def test_all_c08_data_patcher_modified_field_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_modified_field_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2789']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_modified_field_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_check_field_state('), state_text.index('static func source_data_patcher_modified_field_state('))
        self.assertLess(state_text.index('static func source_data_patcher_modified_field_state('), state_text.index('static func source_data_patcher_reset_state('))
        self.assertIn('static func source_data_patcher_modified_field_state(applied: bool, target: Variant, field: String, value: Variant, meta: Variant, usedpatches_has_record: bool, target_is_seq: bool, target_is_array: bool, target_text: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_modified_field(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherModifiedFieldProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_MODIFIED_FIELD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
