import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherDrawNoiseLayersProof.gd'

PROOF_KEYS = ['layer_args_accumulate', 'color_mul_accumulates_alpha_kept', 'multipliers_final', 'layers_zero_col_set_no_ops', 'color_null_prior_kept', 'noise_null_first_layer_stops', 'camera_null_stops_before_mul', 'negative_layers_noop']

EXPECTED_EXPRS = ['    public static void drawNoiseLayers(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy,', '                                       int layers, float layerSpeedM , float layerAlphaM, float layerSclM, float layerColorM){', '        float sspeed = 1f, sscl = 1f, salpha = 1f, offset = 0f;', '        Color col = Tmp.c1.set(color);', '        for(int i = 0; i < layers; i++){', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', '            sspeed *= layerSpeedM;', '            salpha *= layerAlphaM;', '            sscl *= layerSclM;', '            offset += 0.29f;', '            col.mul(layerColorM);']

INPUT_SYMBOLS = ['source_weather_draw_noise_layers_state_input.noise_null', 'source_weather_draw_noise_layers_state_input.noise_width', 'source_weather_draw_noise_layers_state_input.noise_height', 'source_weather_draw_noise_layers_state_input.color_null', 'source_weather_draw_noise_layers_state_input.color', 'source_weather_draw_noise_layers_state_input.noisescl', 'source_weather_draw_noise_layers_state_input.opacity', 'source_weather_draw_noise_layers_state_input.base_speed', 'source_weather_draw_noise_layers_state_input.intensity', 'source_weather_draw_noise_layers_state_input.vwindx', 'source_weather_draw_noise_layers_state_input.vwindy', 'source_weather_draw_noise_layers_state_input.layers', 'source_weather_draw_noise_layers_state_input.layer_speed_m', 'source_weather_draw_noise_layers_state_input.layer_alpha_m', 'source_weather_draw_noise_layers_state_input.layer_scl_m', 'source_weather_draw_noise_layers_state_input.layer_color_m', 'source_weather_draw_noise_layers_state_input.time', 'source_weather_draw_noise_layers_state_input.camera_null', 'source_weather_draw_noise_layers_state_input.camera_x', 'source_weather_draw_noise_layers_state_input.camera_y', 'source_weather_draw_noise_layers_state_input.camera_width', 'source_weather_draw_noise_layers_state_input.camera_height', 'source_weather_draw_noise_layers_state_input.prior_color', 'source_weather_draw_noise_layers_state_input.prior_u', 'source_weather_draw_noise_layers_state_input.prior_v', 'source_weather_draw_noise_layers_state_input.prior_u2', 'source_weather_draw_noise_layers_state_input.prior_v2', 'source_weather_draw_noise_layers_state_input.prior_width', 'source_weather_draw_noise_layers_state_input.prior_height', 'source_weather_draw_noise_layers_state_input.prior_texture_null', 'source_weather_draw_noise_layers_state_result.ops', 'source_weather_draw_noise_layers_state_result.col', 'source_weather_draw_noise_layers_state_result.sspeed', 'source_weather_draw_noise_layers_state_result.sscl', 'source_weather_draw_noise_layers_state_result.salpha', 'source_weather_draw_noise_layers_state_result.offset', 'source_weather_draw_noise_layers_state_result.layers_done', 'source_weather_draw_noise_layers_state_result.region_u', 'source_weather_draw_noise_layers_state_result.region_v', 'source_weather_draw_noise_layers_state_result.region_u2', 'source_weather_draw_noise_layers_state_result.region_v2', 'source_weather_draw_noise_layers_state_result.region_width', 'source_weather_draw_noise_layers_state_result.region_height', 'source_weather_draw_noise_layers_state_result.texture_null', 'source_weather_draw_noise_layers_state_result.alpha_byte', 'source_weather_draw_noise_layers_state_result.thrown_error', 'source_weather_draw_noise_layers_state_result.thrown_stage']


class C08WeatherDrawNoiseLayersTests(unittest.TestCase):
    def test_c08_weather_draw_noise_layers_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.drawNoiseLayers(Texture,Color,float,float,float,float,float,float,int,float,float,float,float)', ledger['N2956']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2956']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_draw_noise_layers_state', ledger['N2956']['godot_owner'])
        self.assertIn('/root/C08WeatherDrawNoiseLayersProof', ledger['N2956']['runtime_proof'])
        for name in ['test_c08_weather_draw_noise_layers_registration', 'test_all_c08_weather_draw_noise_layers_input_evidence_is_exact', 'test_weather_draw_noise_layers_state', 'test_reference_graph_and_actual_c08_weather_draw_noise_layers']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2956']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_noise_layers_state'))
        self.assertTrue(ledger['N2956']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2956']['deferred_exprs']))

    def test_all_c08_weather_draw_noise_layers_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_noise_layers_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2956']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_draw_noise_layers_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_draw_noise_layers_state(', state)
        self.assertLess(state.index('static func source_rain_weather_draw_under_state('), state.index('static func source_weather_draw_noise_layers_state('))
        self.assertLess(state.index('static func source_weather_draw_noise_layers_state('), state.index('static func source_sector_preset_is_hidden_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_draw_noise_layers(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherDrawNoiseLayersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_DRAW_NOISE_LAYERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
