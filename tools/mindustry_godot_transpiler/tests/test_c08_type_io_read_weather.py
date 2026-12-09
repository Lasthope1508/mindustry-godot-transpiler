import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadWeatherProof.gd'

PROOF_KEYS = ['weather_minus_one_is_null', 'weather_value_is_name', 'weather_is_variant', 'weather_returns_one_key_envelope', 'weather_result_has_weather_key', 'weather_deterministic', 'weather_stateless_across_calls', 'weather_zero_is_name']

EXPECTED_EXPRS = ['    public static Weather readWeather(Reads read){', '        short id = read.s();', '        return id == -1 ? null : content.getByID(ContentType.weather, id);', 'public class TypeIO{']


class C08TypeIoReadWeatherTests(unittest.TestCase):
    def test_c08_type_io_read_weather_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readWeather(Reads) (TypeIO.java:1122-1125) is one
        # of the four bundled TypeIO content-ID lookups
        # of N2650 (batch C8-34 SLOT-A1, Tier A).
        # Frame: the GD function receives the values
        # the Java Reads stream would have produced,
        # already read -- there is no stream in GD.
        self.assertIn(
            'TypeIO.readWeather(Reads)',
            ledger['N2650']['java_method'],
        )
        for symbol_name in ['source_type_io_read_weather_state_input.id', 'source_type_io_read_weather_state_input.weather_name', 'source_type_io_read_weather_state_result.weather']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2650']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_weather_state',
            ledger['N2650']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadWeatherProof',
            ledger['N2650']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_weather_registration', 'test_all_c08_type_io_read_weather_input_evidence_is_exact', 'test_type_io_read_weather_state', 'test_reference_graph_and_actual_c08_type_io_read_weather']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2650']['tests'])
        for symbol_name in ['source_type_io_read_weather_state_input.id', 'source_type_io_read_weather_state_input.weather_name', 'source_type_io_read_weather_state_result.weather']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_weather_state'))
        self.assertTrue(ledger['N2650']['deferred_exprs'])

    def test_all_c08_type_io_read_weather_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_weather_state_input.id', 'source_type_io_read_weather_state_input.weather_name', 'source_type_io_read_weather_state_result.weather']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_weather_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2650']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_weather_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readWeather(Reads) (TypeIO.java:1122-1125):
        # the GD function follows the frame of the
        # C8-30 SLOT-A1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (417 -> 1221).
        self.assertIn('static func source_type_io_read_weather_state(id: int, weather_name: Variant) -> Dictionary:', type_io_state)
        self.assertIn('return {"weather": null if id == -1 else weather_name}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_sound_state'), type_io_state.index('static func source_type_io_read_weather_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_weather_state'), type_io_state.index('static func source_type_io_read_trace_info_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_weather(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadWeatherProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_WEATHER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
