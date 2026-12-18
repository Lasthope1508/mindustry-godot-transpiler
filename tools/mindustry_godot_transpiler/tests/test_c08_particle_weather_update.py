import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ParticleWeatherUpdateProof.gd'

PROOF_KEYS = ['impulse_all_units', 'threshold_strict_equal', 'below_threshold_noop', 'negative_speed_noop', 'nan_speed_noop', 'wind_components', 'zero_units', 'speed_product']

EXPECTED_EXPRS = ['        float speed = force * state.intensity * Time.delta;', '        if(speed > 0.001f){', '            float windx = state.windVector.x * speed, windy = state.windVector.y * speed;', '                unit.impulse(windx, windy);']

INPUT_SYMBOLS = ['source_particle_weather_update_state_input.force', 'source_particle_weather_update_state_input.intensity', 'source_particle_weather_update_state_input.time_delta', 'source_particle_weather_update_state_input.wind_x', 'source_particle_weather_update_state_input.wind_y', 'source_particle_weather_update_state_input.units', 'source_particle_weather_update_state_result.speed', 'source_particle_weather_update_state_result.windx', 'source_particle_weather_update_state_result.windy', 'source_particle_weather_update_state_result.ops']


class C08ParticleWeatherUpdateTests(unittest.TestCase):
    def test_c08_particle_weather_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ParticleWeather.update(WeatherState)', ledger['N2848']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2848']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_particle_weather_update_state', ledger['N2848']['godot_owner'])
        self.assertIn('/root/C08ParticleWeatherUpdateProof', ledger['N2848']['runtime_proof'])
        for name in ['test_c08_particle_weather_update_registration', 'test_all_c08_particle_weather_update_input_evidence_is_exact', 'test_particle_weather_update_state', 'test_reference_graph_and_actual_c08_particle_weather_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2848']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_particle_weather_update_state'))
        self.assertTrue(ledger['N2848']['deferred_exprs'])

    def test_all_c08_particle_weather_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_particle_weather_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weather/ParticleWeather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2848']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_particle_weather_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_particle_weather_update_state(', state)
        self.assertLess(state.index('static func source_particle_weather_load_state('), state.index('static func source_particle_weather_update_state('))
        self.assertLess(state.index('static func source_particle_weather_update_state('), state.index('static func source_rain_weather_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_particle_weather_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ParticleWeatherUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PARTICLE_WEATHER_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
