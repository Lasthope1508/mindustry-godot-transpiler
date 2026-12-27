import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RainWeatherDrawUnderProof.gd'

PROOF_KEYS = ['draw_splashes_args_order_exact', 'splashes_forwarded_with_null_elements', 'defaults_forwarded_exact', 'state_null_throws_at_intensity', 'state_null_opacity_not_read', 'intensity_opacity_forwarded_verbatim', 'draw_splashes_throws_after_forward', 'fields_read_order_exact']

EXPECTED_EXPRS = ['    public void drawUnder(WeatherState state){', '        drawSplashes(splashes, sizeMax, density, state.intensity, state.opacity, splashTimeScale, stroke, color, liquid);']

INPUT_SYMBOLS = ['source_rain_weather_draw_under_state_input.splashes', 'source_rain_weather_draw_under_state_input.size_max', 'source_rain_weather_draw_under_state_input.density', 'source_rain_weather_draw_under_state_input.state_null', 'source_rain_weather_draw_under_state_input.intensity', 'source_rain_weather_draw_under_state_input.opacity', 'source_rain_weather_draw_under_state_input.splash_time_scale', 'source_rain_weather_draw_under_state_input.stroke', 'source_rain_weather_draw_under_state_input.color', 'source_rain_weather_draw_under_state_input.liquid', 'source_rain_weather_draw_under_state_input.draw_splashes_throws', 'source_rain_weather_draw_under_state_result.ops', 'source_rain_weather_draw_under_state_result.fields_read', 'source_rain_weather_draw_under_state_result.draw_splashes_called', 'source_rain_weather_draw_under_state_result.thrown_error', 'source_rain_weather_draw_under_state_result.thrown_stage']


class C08RainWeatherDrawUnderTests(unittest.TestCase):
    def test_c08_rain_weather_draw_under_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RainWeather.drawUnder(WeatherState)', ledger['N2924']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2924']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_rain_weather_draw_under_state', ledger['N2924']['godot_owner'])
        self.assertIn('/root/C08RainWeatherDrawUnderProof', ledger['N2924']['runtime_proof'])
        for name in ['test_c08_rain_weather_draw_under_registration', 'test_all_c08_rain_weather_draw_under_input_evidence_is_exact', 'test_rain_weather_draw_under_state', 'test_reference_graph_and_actual_c08_rain_weather_draw_under']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2924']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_rain_weather_draw_under_state'))
        self.assertTrue(ledger['N2924']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2924']['deferred_exprs']))

    def test_all_c08_rain_weather_draw_under_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_rain_weather_draw_under_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weather/RainWeather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2924']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_rain_weather_draw_under_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_rain_weather_draw_under_state(', state)
        self.assertLess(state.index('static func source_rain_weather_draw_over_state('), state.index('static func source_rain_weather_draw_under_state('))
        self.assertLess(state.index('static func source_rain_weather_draw_under_state('), state.index('static func source_sector_preset_is_hidden_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_rain_weather_draw_under(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RainWeatherDrawUnderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RAIN_WEATHER_DRAW_UNDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
