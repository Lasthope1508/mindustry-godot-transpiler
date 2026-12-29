import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ParticleWeatherDrawOverProof.gd'

PROOF_KEYS = ['wind_vector_leg', 'field_wind_and_particles_forward', 'null_state_noop_when_legs_off', 'lazy_noise_load_order', 'dead_col_accumulation', 'layer_progression_args', 'wrap_throw_keeps_noise', 'explosion_stages']

EXPECTED_EXPRS = ['        float windx, windy;', '        if(useWindVector){', '            float speed = baseSpeed * state.intensity;', '            windx = state.windVector.x * speed;', '            windy = state.windVector.y * speed;', '            windx = this.xspeed;', '            windy = this.yspeed;', '        if(drawNoise){', '            if(noise == null){', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', '                noise.setWrap(TextureWrap.repeat);', '                noise.setFilter(TextureFilter.linear);', '            float sspeed = 1f, sscl = 1f, salpha = 1f, offset = 0f;', '            Color col = Tmp.c1.set(noiseColor);', '            for(int i = 0; i < noiseLayers; i++){', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', '                sspeed *= noiseLayerSpeedM;', '                salpha *= noiseLayerAlphaM;', '                sscl *= noiseLayerSclM;', '                offset += 0.29f;', '                col.mul(noiseLayerColorM);', '        if(drawParticles){', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);']

INPUT_SYMBOLS = ['source_particle_weather_draw_over_state_input.use_wind_vector', 'source_particle_weather_draw_over_state_input.base_speed', 'source_particle_weather_draw_over_state_input.state_null', 'source_particle_weather_draw_over_state_input.state_intensity', 'source_particle_weather_draw_over_state_input.wind_vector_x', 'source_particle_weather_draw_over_state_input.wind_vector_y', 'source_particle_weather_draw_over_state_input.xspeed', 'source_particle_weather_draw_over_state_input.yspeed', 'source_particle_weather_draw_over_state_input.draw_noise', 'source_particle_weather_draw_over_state_input.noise_null', 'source_particle_weather_draw_over_state_input.assets_null', 'source_particle_weather_draw_over_state_input.noise_path', 'source_particle_weather_draw_over_state_input.noise_token', 'source_particle_weather_draw_over_state_input.assets_get_throws', 'source_particle_weather_draw_over_state_input.set_wrap_throws', 'source_particle_weather_draw_over_state_input.set_filter_throws', 'source_particle_weather_draw_over_state_input.noise_color_null', 'source_particle_weather_draw_over_state_input.noise_color', 'source_particle_weather_draw_over_state_input.prior_c1', 'source_particle_weather_draw_over_state_input.noise_layers', 'source_particle_weather_draw_over_state_input.noise_scale', 'source_particle_weather_draw_over_state_input.state_opacity', 'source_particle_weather_draw_over_state_input.opacity_multiplier', 'source_particle_weather_draw_over_state_input.noise_layer_speed_m', 'source_particle_weather_draw_over_state_input.noise_layer_alpha_m', 'source_particle_weather_draw_over_state_input.noise_layer_scl_m', 'source_particle_weather_draw_over_state_input.noise_layer_color_m', 'source_particle_weather_draw_over_state_input.draw_noise_throws', 'source_particle_weather_draw_over_state_input.draw_particles', 'source_particle_weather_draw_over_state_input.region', 'source_particle_weather_draw_over_state_input.color', 'source_particle_weather_draw_over_state_input.size_min', 'source_particle_weather_draw_over_state_input.size_max', 'source_particle_weather_draw_over_state_input.density', 'source_particle_weather_draw_over_state_input.min_alpha', 'source_particle_weather_draw_over_state_input.max_alpha', 'source_particle_weather_draw_over_state_input.sin_scl_min', 'source_particle_weather_draw_over_state_input.sin_scl_max', 'source_particle_weather_draw_over_state_input.sin_mag_min', 'source_particle_weather_draw_over_state_input.sin_mag_max', 'source_particle_weather_draw_over_state_input.random_particle_rotation', 'source_particle_weather_draw_over_state_input.draw_particles_throws', 'source_particle_weather_draw_over_state_result.ops', 'source_particle_weather_draw_over_state_result.windx', 'source_particle_weather_draw_over_state_result.windy', 'source_particle_weather_draw_over_state_result.noise', 'source_particle_weather_draw_over_state_result.noise_assigned', 'source_particle_weather_draw_over_state_result.layers', 'source_particle_weather_draw_over_state_result.c1', 'source_particle_weather_draw_over_state_result.draw_particles_args', 'source_particle_weather_draw_over_state_result.loop_truncated', 'source_particle_weather_draw_over_state_result.thrown_error', 'source_particle_weather_draw_over_state_result.thrown_stage']


class C08ParticleWeatherDrawOverTests(unittest.TestCase):
    def test_c08_particle_weather_draw_over_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ParticleWeather.drawOver(WeatherState)', ledger['N2962']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2962']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_particle_weather_draw_over_state', ledger['N2962']['godot_owner'])
        self.assertIn('/root/C08ParticleWeatherDrawOverProof', ledger['N2962']['runtime_proof'])
        for name in ['test_c08_particle_weather_draw_over_registration', 'test_all_c08_particle_weather_draw_over_input_evidence_is_exact', 'test_particle_weather_draw_over_state', 'test_reference_graph_and_actual_c08_particle_weather_draw_over']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2962']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_particle_weather_draw_over_state'))
        self.assertTrue(ledger['N2962']['deferred_exprs'])
        self.assertTrue(any('owned shared' in d.lower() for d in ledger['N2962']['deferred_exprs']))

    def test_all_c08_particle_weather_draw_over_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_particle_weather_draw_over_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weather/ParticleWeather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2962']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_particle_weather_draw_over_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_particle_weather_draw_over_state(', state)
        self.assertLess(state.index('static func source_particle_weather_update_state('), state.index('static func source_particle_weather_draw_over_state('))
        self.assertLess(state.index('static func source_particle_weather_draw_over_state('), state.index('static func source_rain_weather_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_particle_weather_draw_over(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ParticleWeatherDrawOverProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PARTICLE_WEATHER_DRAW_OVER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
