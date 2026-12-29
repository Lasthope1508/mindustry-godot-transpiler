import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherDrawParticlesProof.gd'

PROOF_KEYS = ['seed_total_color_order', 'deterministic_particle_sequence', 'rotation_consumes_rand', 'mod_wraps_into_bounds', 'overlap_alpha_rect_pairs', 'nonpositive_total_still_resets', 'density_zero_total_saturates', 'explosion_stages']

EXPECTED_EXPRS = ['    public static void drawParticles(TextureRegion region, Color color,', '                              float sizeMin, float sizeMax,', '                              float density, float intensity, float opacity,', '                              float windx, float windy,', '                              float minAlpha, float maxAlpha,', '                              float sinSclMin, float sinSclMax, float sinMagMin, float sinMagMax,', '                              boolean randomParticleRotation){', '        rand.setSeed(0);', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', '        Tmp.r1.grow(sizeMax * 1.5f);', '        Core.camera.bounds(Tmp.r2);', '        int total = (int)(Tmp.r1.area() / density * intensity);', '        Draw.color(color, opacity);', '            float scl = rand.random(0.5f, 1f);', '            float scl2 = rand.random(0.5f, 1f);', '            float size = rand.random(sizeMin, sizeMax);', '            float x = (rand.random(0f, boundMax) + Time.time * windx * scl2);', '            float y = (rand.random(0f, boundMax) + Time.time * windy * scl);', '            float alpha = rand.random(minAlpha, maxAlpha);', '            float rotation = randomParticleRotation ? rand.random(0f, 360f) : 0f;', '            x += Mathf.sin(y, rand.random(sinSclMin, sinSclMax), rand.random(sinMagMin, sinMagMax));', '            x -= Tmp.r1.x;', '            y -= Tmp.r1.y;', '            x = Mathf.mod(x, Tmp.r1.width);', '            y = Mathf.mod(y, Tmp.r1.height);', '            x += Tmp.r1.x;', '            y += Tmp.r1.y;', '            if(Tmp.r3.setCentered(x, y, size).overlaps(Tmp.r2)){', '                Draw.alpha(alpha * opacity);', '                Draw.rect(region, x, y, size, size, rotation);']

INPUT_SYMBOLS = ['source_weather_draw_particles_state_input.region_null', 'source_weather_draw_particles_state_input.color_null', 'source_weather_draw_particles_state_input.color', 'source_weather_draw_particles_state_input.size_min', 'source_weather_draw_particles_state_input.size_max', 'source_weather_draw_particles_state_input.density', 'source_weather_draw_particles_state_input.intensity', 'source_weather_draw_particles_state_input.opacity', 'source_weather_draw_particles_state_input.windx', 'source_weather_draw_particles_state_input.windy', 'source_weather_draw_particles_state_input.min_alpha', 'source_weather_draw_particles_state_input.max_alpha', 'source_weather_draw_particles_state_input.sin_scl_min', 'source_weather_draw_particles_state_input.sin_scl_max', 'source_weather_draw_particles_state_input.sin_mag_min', 'source_weather_draw_particles_state_input.sin_mag_max', 'source_weather_draw_particles_state_input.random_particle_rotation', 'source_weather_draw_particles_state_input.time', 'source_weather_draw_particles_state_input.camera_null', 'source_weather_draw_particles_state_input.camera_x', 'source_weather_draw_particles_state_input.camera_y', 'source_weather_draw_particles_state_input.camera_width', 'source_weather_draw_particles_state_input.camera_height', 'source_weather_draw_particles_state_input.graphics_width', 'source_weather_draw_particles_state_input.graphics_height', 'source_weather_draw_particles_state_input.min_scale', 'source_weather_draw_particles_state_input.rect_throws', 'source_weather_draw_particles_state_input.prior_r1', 'source_weather_draw_particles_state_input.prior_r2', 'source_weather_draw_particles_state_result.ops', 'source_weather_draw_particles_state_result.particles', 'source_weather_draw_particles_state_result.total', 'source_weather_draw_particles_state_result.r1', 'source_weather_draw_particles_state_result.r2', 'source_weather_draw_particles_state_result.drawn_count', 'source_weather_draw_particles_state_result.rand_draws', 'source_weather_draw_particles_state_result.loop_truncated', 'source_weather_draw_particles_state_result.seed_applied', 'source_weather_draw_particles_state_result.thrown_error', 'source_weather_draw_particles_state_result.thrown_stage']


class C08WeatherDrawParticlesTests(unittest.TestCase):
    def test_c08_weather_draw_particles_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.drawParticles(TextureRegion,Color,float,float,float,float,float,float,float,float,float,float,float,float,float,boolean)', ledger['N2959']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2959']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_draw_particles_state', ledger['N2959']['godot_owner'])
        self.assertIn('/root/C08WeatherDrawParticlesProof', ledger['N2959']['runtime_proof'])
        for name in ['test_c08_weather_draw_particles_registration', 'test_all_c08_weather_draw_particles_input_evidence_is_exact', 'test_weather_draw_particles_state', 'test_reference_graph_and_actual_c08_weather_draw_particles']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2959']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_particles_state'))
        self.assertTrue(ledger['N2959']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2959']['deferred_exprs']))

    def test_all_c08_weather_draw_particles_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_particles_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2959']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_draw_particles_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_draw_particles_state(', state)
        self.assertLess(state.index('static func source_weather_update_effect_state('), state.index('static func source_weather_draw_particles_state('))
        self.assertLess(state.index('static func source_weather_draw_particles_state('), state.index('static func source_weather_is_hidden_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_draw_particles(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherDrawParticlesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_DRAW_PARTICLES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
