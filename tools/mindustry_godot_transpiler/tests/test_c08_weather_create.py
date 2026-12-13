import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherCreateProof.gd'

PROOF_KEYS = ['weather_create_intensity_one', 'weather_create_entity_identity', 'weather_create_weather_identity', 'weather_create_life_duration', 'weather_create_ops_order', 'weather_create_clamp_applied', 'weather_create_result_keys', 'weather_create_wind_untouched']

EXPECTED_EXPRS = ['public class Weather extends UnlockableContent{', '    public WeatherState create(){', '        return create(1f);', '    }']

INPUT_SYMBOLS = ['source_weather_create_input.weather', 'source_weather_create_input.duration', 'source_weather_create_input.entity', 'source_weather_create_result.entity', 'source_weather_create_result.entity_ops']


class C08WeatherCreateTests(unittest.TestCase):
    def test_c08_weather_create_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.create()', ledger['N2760']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2760']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_create_state', ledger['N2760']['godot_owner'])
        self.assertIn('/root/C08WeatherCreateProof', ledger['N2760']['runtime_proof'])
        for name in ['test_c08_weather_create_registration', 'test_all_c08_weather_create_input_evidence_is_exact', 'test_weather_create_state', 'test_reference_graph_and_actual_c08_weather_create']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2760']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_create_state'))
        self.assertTrue(ledger['N2760']['deferred_exprs'])

    def test_all_c08_weather_create_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_create_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2760']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_create_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unit_type_is_hidden_state('), state_text.index('static func source_weather_create_state('))
        self.assertLess(state_text.index('static func source_weather_create_state('), state_text.index('static func source_weather_create_intensity_state('))
        self.assertIn('static func source_weather_create_state(weather: Dictionary, duration: float, entity: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_create(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherCreateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_CREATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
