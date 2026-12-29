import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherDrawNoiseProof.gd'

PROOF_KEYS = ['alpha_tint_rect_order', 'region_scroll_wrap', 'negative_height_rect', 'color_null_after_alpha', 'noise_null_at_region_set', 'camera_null_at_bounds', 'zero_noisescl_inf_scale', 'opacity_clamped_byte']

EXPECTED_EXPRS = ['    public static void drawNoise(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy, float offset){', '        Draw.alpha(opacity);', '        Draw.tint(color);', '        float speed = baseSpeed * intensity;', '        float windx = vwindx * speed, windy = vwindy * speed;', '        float scale = 1f / noisescl;', '        float scroll = Time.time * scale + offset;', '        Tmp.tr1.texture = noise;', '        Core.camera.bounds(Tmp.r1);', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', '        Tmp.tr1.scroll(-windx * scroll, -windy * scroll);', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);']

INPUT_SYMBOLS = ['source_weather_draw_noise_state_input.noise_null', 'source_weather_draw_noise_state_input.noise_width', 'source_weather_draw_noise_state_input.noise_height', 'source_weather_draw_noise_state_input.color_null', 'source_weather_draw_noise_state_input.color', 'source_weather_draw_noise_state_input.noisescl', 'source_weather_draw_noise_state_input.opacity', 'source_weather_draw_noise_state_input.base_speed', 'source_weather_draw_noise_state_input.intensity', 'source_weather_draw_noise_state_input.vwindx', 'source_weather_draw_noise_state_input.vwindy', 'source_weather_draw_noise_state_input.offset', 'source_weather_draw_noise_state_input.time', 'source_weather_draw_noise_state_input.camera_null', 'source_weather_draw_noise_state_input.camera_x', 'source_weather_draw_noise_state_input.camera_y', 'source_weather_draw_noise_state_input.camera_width', 'source_weather_draw_noise_state_input.camera_height', 'source_weather_draw_noise_state_input.prior_u', 'source_weather_draw_noise_state_input.prior_v', 'source_weather_draw_noise_state_input.prior_u2', 'source_weather_draw_noise_state_input.prior_v2', 'source_weather_draw_noise_state_input.prior_width', 'source_weather_draw_noise_state_input.prior_height', 'source_weather_draw_noise_state_input.prior_texture_null', 'source_weather_draw_noise_state_result.ops', 'source_weather_draw_noise_state_result.alpha_byte', 'source_weather_draw_noise_state_result.tint_color', 'source_weather_draw_noise_state_result.speed', 'source_weather_draw_noise_state_result.windx', 'source_weather_draw_noise_state_result.windy', 'source_weather_draw_noise_state_result.scale', 'source_weather_draw_noise_state_result.scroll', 'source_weather_draw_noise_state_result.bounds', 'source_weather_draw_noise_state_result.region_u', 'source_weather_draw_noise_state_result.region_v', 'source_weather_draw_noise_state_result.region_u2', 'source_weather_draw_noise_state_result.region_v2', 'source_weather_draw_noise_state_result.region_width', 'source_weather_draw_noise_state_result.region_height', 'source_weather_draw_noise_state_result.texture_null', 'source_weather_draw_noise_state_result.thrown_error', 'source_weather_draw_noise_state_result.thrown_stage']


class C08WeatherDrawNoiseTests(unittest.TestCase):
    def test_c08_weather_draw_noise_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.drawNoise(Texture,Color,float,float,float,float,float,float,float)', ledger['N2956']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2956']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_draw_noise_state', ledger['N2956']['godot_owner'])
        self.assertIn('/root/C08WeatherDrawNoiseProof', ledger['N2956']['runtime_proof'])
        for name in ['test_c08_weather_draw_noise_registration', 'test_all_c08_weather_draw_noise_input_evidence_is_exact', 'test_weather_draw_noise_state', 'test_reference_graph_and_actual_c08_weather_draw_noise']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2956']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_noise_state'))
        self.assertTrue(ledger['N2956']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2956']['deferred_exprs']))

    def test_all_c08_weather_draw_noise_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_noise_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2956']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_draw_noise_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_draw_noise_state(', state)
        self.assertLess(state.index('static func source_weather_draw_noise_layers_state('), state.index('static func source_weather_draw_noise_state('))
        self.assertLess(state.index('static func source_weather_draw_noise_state('), state.index('static func source_sector_preset_is_hidden_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_draw_noise(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherDrawNoiseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_DRAW_NOISE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
