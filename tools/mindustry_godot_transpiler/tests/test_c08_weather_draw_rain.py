import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherDrawRainProof.gd'

PROOF_KEYS = ['seed_total_stroke_color_order', 'deterministic_rain_sequence', 'no_reset_asymmetry', 'mod_wraps_into_bounds', 'overlap_alpha_line_pairs', 'nonpositive_total_still_strokes', 'density_zero_total_saturates', 'explosion_stages']

EXPECTED_EXPRS = ['    public static void drawRain(float sizeMin, float sizeMax, float xspeed, float yspeed, float density, float intensity, float stroke, Color color){', '        float padding = sizeMax*0.9f;', '        Tmp.r1.grow(padding);', '        Lines.stroke(stroke);', '        float alpha = Draw.getColorAlpha();', '        Draw.color(color);', '            float x = (rand.random(0f, boundMax) + Time.time * xspeed * scl2);', '            float y = (rand.random(0f, boundMax) - Time.time * yspeed * scl);', '            float tint = rand.random(1f) * alpha;', '                Draw.alpha(tint);', '                Lines.lineAngle(x, y, Angles.angle(xspeed * scl2, - yspeed * scl), size/2f);']

INPUT_SYMBOLS = ['source_weather_draw_rain_state_input.size_min', 'source_weather_draw_rain_state_input.size_max', 'source_weather_draw_rain_state_input.xspeed', 'source_weather_draw_rain_state_input.yspeed', 'source_weather_draw_rain_state_input.density', 'source_weather_draw_rain_state_input.intensity', 'source_weather_draw_rain_state_input.stroke', 'source_weather_draw_rain_state_input.color_null', 'source_weather_draw_rain_state_input.color', 'source_weather_draw_rain_state_input.prior_alpha_byte', 'source_weather_draw_rain_state_input.time', 'source_weather_draw_rain_state_input.camera_null', 'source_weather_draw_rain_state_input.camera_x', 'source_weather_draw_rain_state_input.camera_y', 'source_weather_draw_rain_state_input.camera_width', 'source_weather_draw_rain_state_input.camera_height', 'source_weather_draw_rain_state_input.graphics_width', 'source_weather_draw_rain_state_input.graphics_height', 'source_weather_draw_rain_state_input.min_scale', 'source_weather_draw_rain_state_input.line_throws', 'source_weather_draw_rain_state_input.prior_r1', 'source_weather_draw_rain_state_input.prior_r2', 'source_weather_draw_rain_state_result.ops', 'source_weather_draw_rain_state_result.particles', 'source_weather_draw_rain_state_result.total', 'source_weather_draw_rain_state_result.r1', 'source_weather_draw_rain_state_result.r2', 'source_weather_draw_rain_state_result.drawn_count', 'source_weather_draw_rain_state_result.rand_draws', 'source_weather_draw_rain_state_result.loop_truncated', 'source_weather_draw_rain_state_result.seed_applied', 'source_weather_draw_rain_state_result.alpha', 'source_weather_draw_rain_state_result.thrown_error', 'source_weather_draw_rain_state_result.thrown_stage']


class C08WeatherDrawRainTests(unittest.TestCase):
    def test_c08_weather_draw_rain_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.drawRain(float,float,float,float,float,float,float,Color)', ledger['N2960']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2960']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_draw_rain_state', ledger['N2960']['godot_owner'])
        self.assertIn('/root/C08WeatherDrawRainProof', ledger['N2960']['runtime_proof'])
        for name in ['test_c08_weather_draw_rain_registration', 'test_all_c08_weather_draw_rain_input_evidence_is_exact', 'test_weather_draw_rain_state', 'test_reference_graph_and_actual_c08_weather_draw_rain']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2960']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_rain_state'))
        self.assertTrue(ledger['N2960']['deferred_exprs'])
        self.assertTrue(any('owned shared' in d.lower() for d in ledger['N2960']['deferred_exprs']))

    def test_all_c08_weather_draw_rain_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_rain_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2960']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_draw_rain_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_draw_rain_state(', state)
        self.assertLess(state.index('static func source_weather_draw_particles_state('), state.index('static func source_weather_draw_rain_state('))
        self.assertLess(state.index('static func source_weather_draw_rain_state('), state.index('static func source_weather_is_hidden_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_draw_rain(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherDrawRainProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_DRAW_RAIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
