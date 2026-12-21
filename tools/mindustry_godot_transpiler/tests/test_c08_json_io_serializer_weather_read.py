import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOSerializerWeatherReadProof.gd'

PROOF_KEYS = ['result_returned', 'op_shape', 'completed', 'null_result_kept', 'null_name_lookup', 'type_ignored', 'name_verbatim', 'no_fallback']

EXPECTED_EXPRS = ['            public Weather read(Json json, JsonValue jsonData, Class type){', '                return Vars.content.getByName(ContentType.weather, jsonData.asString());']

INPUT_SYMBOLS = ['source_json_io_serializer_weather_read_state_input.as_string', 'source_json_io_serializer_weather_read_state_input.lookup_result', 'source_json_io_serializer_weather_read_state_input.type', 'source_json_io_serializer_weather_read_state_result.ops', 'source_json_io_serializer_weather_read_state_result.result', 'source_json_io_serializer_weather_read_state_result.completed']


class C08JsonIOSerializerWeatherReadTests(unittest.TestCase):
    def test_c08_json_io_serializer_weather_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.read(Json,JsonValue,Class)', ledger['N2863']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2863']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_serializer_weather_read_state', ledger['N2863']['godot_owner'])
        self.assertIn('/root/C08JsonIOSerializerWeatherReadProof', ledger['N2863']['runtime_proof'])
        for name in ['test_c08_json_io_serializer_weather_read_registration', 'test_all_c08_json_io_serializer_weather_read_input_evidence_is_exact', 'test_json_io_serializer_weather_read_state', 'test_reference_graph_and_actual_c08_json_io_serializer_weather_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2863']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_weather_read_state'))
        self.assertTrue(ledger['N2863']['deferred_exprs'])

    def test_all_c08_json_io_serializer_weather_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_weather_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2863']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_serializer_weather_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_serializer_weather_write_state('), state_text.index('static func source_json_io_serializer_weather_read_state('))
        self.assertLess(state_text.index('static func source_json_io_serializer_weather_read_state('), state_text.index('static func source_json_io_serializer_unit_type_write_state('))
        self.assertIn('static func source_json_io_serializer_weather_read_state(as_string: Variant, lookup_result: Variant, type: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_serializer_weather_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOSerializerWeatherReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_SERIALIZER_WEATHER_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
