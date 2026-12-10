import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherResolveProof.gd'

PROOF_KEYS = ['resolve_null_object', 'resolve_root_valid_type', 'resolve_root_invalid_type', 'resolve_seq_valid_index', 'resolve_seq_invalid_number', 'resolve_seq_out_of_bounds', 'resolve_map_legs', 'resolve_field_legs']

EXPECTED_EXPRS = ['    Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{', '        if(object == null) return null;', '        if(object == root){', '                warn("Invalid content type: " + field);', '            return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};', '        }else if(object instanceof Seq<?> || object.getClass().isArray()){', '            int i = Strings.parseInt(field);', '            if(i == Integer.MIN_VALUE){', '                warn("Invalid number for array access: \'@\'", field);', '            }else if(i < 0 || i >= length){', '                warn("Number outside of array bounds: \'" + field + "\' (length is " + length + ")");', '            return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};', '        }else if(object instanceof ObjectMap map){', '            Object key = convertKeyType(field, metadata.keyType);', '            if(key == null){', '                warn("Null key: \'@\'", field);', '            Object mapValue = map.get(key);', '            if(mapValue == null){', '                warn("No key found: \'@\'", field);', '            return new Object[]{mapValue, null};', '            var fields = parser.getJson().getFields(actualType);', '            var fdata = fields.get(field);', '                if(checkField(fdata.field)) return null;', '                return new Object[]{fdata.field.get(object), new FieldData(fdata)};', '                warn("Unknown field: \'@\' for \'@\'", field, actualType.getName());', '            reset(() -> {', '                    seq.set(i, prev);', 'public class DataPatcher{']

INPUT_SYMBOLS = ['source_data_patcher_resolve_state_input.field', 'source_data_patcher_resolve_state_input.object_kind', 'source_data_patcher_resolve_state_input.content_type', 'source_data_patcher_resolve_state_input.content_names', 'source_data_patcher_resolve_state_input.index', 'source_data_patcher_resolve_state_input.length', 'source_data_patcher_resolve_state_input.prev_value', 'source_data_patcher_resolve_state_input.is_seq', 'source_data_patcher_resolve_state_input.seq_field_data', 'source_data_patcher_resolve_state_input.converted_key', 'source_data_patcher_resolve_state_input.map_value', 'source_data_patcher_resolve_state_input.field_data', 'source_data_patcher_resolve_state_input.field_cannot_edit', 'source_data_patcher_resolve_state_input.actual_type_name', 'source_data_patcher_resolve_state_result.result', 'source_data_patcher_resolve_state_result.warnings', 'source_data_patcher_resolve_state_result.reset']


class C08DataPatcherResolveTests(unittest.TestCase):
    def test_c08_data_patcher_resolve_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataPatcher.resolve(Object, String, FieldData) (mod/DataPatcher.java)
        # is the single method of N2666 (batch C8-38, C8-31 SLOT-C6, Tier C):
        #     Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{
        #         if(object == null) return null;
        #         if(object == root){
        #             ContentType ctype = nameToType.get(field);
        #             if(ctype == null){
        #                 warn("Invalid content type: " + field);
        #                 return null;
        #             }
        #             return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};
        #         }else if(object instanceof Seq<?> || object.getClass().isArray()){
        #             int i = Strings.parseInt(field);
        #             int length = object instanceof Seq s ? s.size : Array.getLength(object);
        #             if(i == Integer.MIN_VALUE){
        #                 warn("Invalid number for array access: '@'", field);
        #                 return null;
        #             }else if(i < 0 || i >= length){
        #                 warn("Number outside of array bounds: '" + field + "' (length is " + length + ")");
        #                 return null;
        #             }
        #             Object prev = object instanceof Seq s ? s.get(i) : Array.get(object, i);
        #             reset(() -> {
        #                 if(object instanceof Seq seq){
        #                     seq.set(i, prev);
        #                 }else{
        #                     Array.set(object, i, prev);
        #                 }
        #             });
        #             return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};
        #         }else if(object instanceof ObjectMap map){
        #             Object key = convertKeyType(field, metadata.keyType);
        #             if(key == null){
        #                 warn("Null key: '@'", field);
        #                 return null;
        #             }
        #             Object mapValue = map.get(key);
        #             if(mapValue == null){
        #                 warn("No key found: '@'", field);
        #                 return null;
        #             }
        #             return new Object[]{mapValue, null};
        #         }else{
        #             Class<?> actualType = object.getClass();
        #             if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();
        #             var fields = parser.getJson().getFields(actualType);
        #             var fdata = fields.get(field);
        #             if(fdata != null){
        #                 if(checkField(fdata.field)) return null;
        #                 return new Object[]{fdata.field.get(object), new FieldData(fdata)};
        #             }else{
        #                 warn("Unknown field: '@' for '@'", field, actualType.getName());
        #                 return null;
        #             }
        #         }
        #     }
        self.assertIn(
            'DataPatcher.resolve(Object, String, FieldData)',
            ledger['N2666']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2666']['source_symbols'],
                )
        self.assertIn(
            'SourceDataPatcherState.source_data_patcher_resolve_state',
            ledger['N2666']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataPatcherResolveProof',
            ledger['N2666']['runtime_proof'],
        )
        for name in ['test_c08_data_patcher_resolve_registration', 'test_all_c08_data_patcher_resolve_input_evidence_is_exact', 'test_data_patcher_resolve_state', 'test_reference_graph_and_actual_c08_data_patcher_resolve']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2666']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_resolve_state'))
        self.assertTrue(ledger['N2666']['deferred_exprs'])

    def test_all_c08_data_patcher_resolve_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_resolve_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2666']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_resolve_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # DataPatcher.resolve(Object, String, FieldData) (mod/DataPatcher.java):
        # the GD function follows the frame of the
        # C8-31 SLOT-C6 draft: the object kind and every
        # live lookup arrive precomputed (content type +
        # names for the root leg, parsed index + length +
        # prev value for the Seq/array leg, converted key +
        # map value for the ObjectMap leg, field data +
        # checkField result for the reflection leg); GD only
        # runs the branch decisions, formats the warn() lines
        # into a warnings list, and describes the reset()
        # callback as a reset descriptor. Function order in
        # the GD file follows the Java order: resolve (684)
        # sits after getAddedContent (298) and before
        # checkField (745).
        self.assertIn('static func source_data_patcher_resolve_state(field: String, object_kind: String, content_type, content_names: Array, index: int, length: int, prev_value, is_seq: bool, seq_field_data, converted_key, map_value, field_data, field_cannot_edit: bool, actual_type_name: String) -> Dictionary:', state_text)
        self.assertIn('return {"result": null, "warnings": warnings, "reset": null}', state_text)
        self.assertIn('"reset": {"index": index, "prev_value": prev_value, "is_seq": is_seq}', state_text)
        self.assertLess(state_text.index('static func source_data_patcher_get_added_content_state'), state_text.index('static func source_data_patcher_resolve_state'))
        self.assertLess(state_text.index('static func source_data_patcher_resolve_state'), state_text.index('static func source_data_patcher_check_field_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_resolve(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherResolveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_RESOLVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
