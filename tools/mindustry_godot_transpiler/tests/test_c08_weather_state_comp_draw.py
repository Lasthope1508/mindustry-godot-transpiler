import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherStateCompDrawProof.gd'

PROOF_KEYS = ['guard_short_circuit_alpha', 'guard_short_circuit_flags', 'registration_order_layers', 'lambda_execution_layer_order', 'alpha_product_float32', 'null_weather_registration_ok', 'null_weather_lambda_explodes', 'throw_skips_reset']

EXPECTED_EXPRS = ['        public void draw(){', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', '                Draw.draw(Layer.weather, () -> {', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', '                    weather.drawOver(self());', '                    Draw.reset();', '                Draw.draw(Layer.debris, () -> {', '                    weather.drawUnder(self());']

INPUT_SYMBOLS = ['source_weather_state_comp_draw_state_input.weather_alpha', 'source_weather_state_comp_draw_state_input.draw_weather', 'source_weather_state_comp_draw_state_input.settings_show_weather', 'source_weather_state_comp_draw_state_input.opacity', 'source_weather_state_comp_draw_state_input.weather_null', 'source_weather_state_comp_draw_state_input.weather_opacity_multiplier', 'source_weather_state_comp_draw_state_input.execute_layers', 'source_weather_state_comp_draw_state_input.draw_over_throws', 'source_weather_state_comp_draw_state_input.draw_under_throws', 'source_weather_state_comp_draw_state_result.registered', 'source_weather_state_comp_draw_state_result.lambda_ops', 'source_weather_state_comp_draw_state_result.alpha', 'source_weather_state_comp_draw_state_result.draw_weather_read', 'source_weather_state_comp_draw_state_result.settings_read', 'source_weather_state_comp_draw_state_result.thrown_error', 'source_weather_state_comp_draw_state_result.thrown_stage']


class C08WeatherStateCompDrawTests(unittest.TestCase):
    def test_c08_weather_state_comp_draw_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.WeatherStateComp.draw()', ledger['N2962']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2962']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_state_comp_draw_state', ledger['N2962']['godot_owner'])
        self.assertIn('/root/C08WeatherStateCompDrawProof', ledger['N2962']['runtime_proof'])
        for name in ['test_c08_weather_state_comp_draw_registration', 'test_all_c08_weather_state_comp_draw_input_evidence_is_exact', 'test_weather_state_comp_draw_state', 'test_reference_graph_and_actual_c08_weather_state_comp_draw']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2962']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_state_comp_draw_state'))
        self.assertTrue(ledger['N2962']['deferred_exprs'])
        self.assertTrue(any('owned shared' in d.lower() for d in ledger['N2962']['deferred_exprs']))

    def test_all_c08_weather_state_comp_draw_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_state_comp_draw_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2962']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_state_comp_draw_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_state_comp_draw_state(', state)
        self.assertLess(state.index('static func source_weather_weather_state_comp_update_state('), state.index('static func source_weather_state_comp_draw_state('))
        self.assertLess(state.index('static func source_weather_state_comp_draw_state('), state.index('static func source_particle_weather_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_state_comp_draw(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherStateCompDrawProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_STATE_COMP_DRAW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
