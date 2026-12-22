import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOSerializerMapObjectivesWriteProof.gd'

PROOF_KEYS = ['array_frame_order', 'anonymous_superclass', 'parents_index_of', 'editor_pos_pack', 'null_exec_throws', 'null_object_partial', 'empty_exec', 'completed_true']

EXPECTED_EXPRS = ['            public void write(Json json, MapObjectives exec, Class knownType){', '                json.writeArrayStart();', '                for(var obj : exec){', '                    json.writeObjectStart(obj.getClass().isAnonymousClass() ? obj.getClass().getSuperclass() : obj.getClass(), null);', '                    json.writeFields(obj);', '                    json.writeArrayStart("parents");', '                    for(var parent : obj.parents){', '                        json.writeValue(exec.all.indexOf(parent));', '                    json.writeArrayEnd();', '                    json.writeValue("editorPos", Point2.pack(obj.editorX, obj.editorY));', '                    json.writeObjectEnd();']

INPUT_SYMBOLS = ['source_json_io_serializer_map_objectives_write_state_input.exec_present', 'source_json_io_serializer_map_objectives_write_state_input.objectives', 'source_json_io_serializer_map_objectives_write_state_input.known_type', 'source_json_io_serializer_map_objectives_write_state_result.ops', 'source_json_io_serializer_map_objectives_write_state_result.written', 'source_json_io_serializer_map_objectives_write_state_result.error', 'source_json_io_serializer_map_objectives_write_state_result.completed']


class C08JsonIoSerializerMapObjectivesWriteTests(unittest.TestCase):
    def test_c08_json_io_serializer_map_objectives_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.write(Json,MapObjectives,Class)', ledger['N2875']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2875']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_serializer_map_objectives_write_state', ledger['N2875']['godot_owner'])
        self.assertIn('/root/C08JsonIOSerializerMapObjectivesWriteProof', ledger['N2875']['runtime_proof'])
        for name in ['test_c08_json_io_serializer_map_objectives_write_registration', 'test_all_c08_json_io_serializer_map_objectives_write_input_evidence_is_exact', 'test_json_io_serializer_map_objectives_write_state', 'test_reference_graph_and_actual_c08_json_io_serializer_map_objectives_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2875']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_map_objectives_write_state'))
        self.assertTrue(ledger['N2875']['deferred_exprs'])

    def test_all_c08_json_io_serializer_map_objectives_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_map_objectives_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2875']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_serializer_map_objectives_write_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_serializer_unlockable_content_read_state('), state_text.index('static func source_json_io_serializer_map_objectives_write_state('))
        self.assertLess(state_text.index('static func source_json_io_serializer_map_objectives_write_state('), state_text.index('static func source_json_io_serializer_map_objectives_read_state('))
        self.assertIn('static func source_json_io_serializer_map_objectives_write_state(exec_present: bool, objectives: Array, known_type: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_serializer_map_objectives_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOSerializerMapObjectivesWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_SERIALIZER_MAP_OBJECTIVES_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
