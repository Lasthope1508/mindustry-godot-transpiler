import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherDrawSplashesProof.gd'

PROOF_KEYS = ['order_total_stroke_seed','deterministic_splash_sequence','liquid_leg_identity_null','dry_leg_slope_lines','neither_leg_no_draw_ops','nonpositive_and_saturating_total','negative_time_life_pos','explosion_stages']

EXPECTED_EXPRS = ['    public static void drawSplashes(TextureRegion[] splashes, float padding, float density, float intensity, float opacity, float timeScale, float stroke, Color color, Liquid splasher){', '        int total = (int)(Tmp.r1.area() / density * intensity) / 2;', '        float t = Time.time / timeScale;', '            float offset = rand.random(0f, 1f);', '            float time = t + offset;', '            int pos = (int)((time));', '            float life = time % 1f;', '            float x = (rand.random(0f, boundMax) + pos*953);', '            float y = (rand.random(0f, boundMax) - pos*453);', '            if(Tmp.r3.setCentered(x, y, life * 4f).overlaps(Tmp.r2)){', '                Tile tile = world.tileWorld(x, y);', '                if(tile != null && tile.floor().liquidDrop == splasher){', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', '                    Draw.rect(splashes[(int)(life * (splashes.length - 1))], x, y);', '                }else if(tile != null && tile.floor().liquidDrop == null && !tile.floor().solid){', '                    Draw.color(color);', '                    Draw.alpha(Mathf.slope(life) * opacity);', '                    float space = 45f;', '                    for(int j : Mathf.signs){', '                        Tmp.v1.trns(90f + j*space, 1f + 5f * life);', '                        Lines.lineAngle(x + Tmp.v1.x, y + Tmp.v1.y, 90f + j*space, 3f * (1f - life));']

INPUT_SYMBOLS = ['source_weather_draw_splashes_state_input.splashes', 'source_weather_draw_splashes_state_input.splashes_null', 'source_weather_draw_splashes_state_input.padding', 'source_weather_draw_splashes_state_input.density', 'source_weather_draw_splashes_state_input.intensity', 'source_weather_draw_splashes_state_input.opacity', 'source_weather_draw_splashes_state_input.time_scale', 'source_weather_draw_splashes_state_input.stroke', 'source_weather_draw_splashes_state_input.color_null', 'source_weather_draw_splashes_state_input.color', 'source_weather_draw_splashes_state_input.splasher_null', 'source_weather_draw_splashes_state_input.splasher', 'source_weather_draw_splashes_state_input.time', 'source_weather_draw_splashes_state_input.camera_null', 'source_weather_draw_splashes_state_input.camera_x', 'source_weather_draw_splashes_state_input.camera_y', 'source_weather_draw_splashes_state_input.camera_width', 'source_weather_draw_splashes_state_input.camera_height', 'source_weather_draw_splashes_state_input.graphics_width', 'source_weather_draw_splashes_state_input.graphics_height', 'source_weather_draw_splashes_state_input.min_scale', 'source_weather_draw_splashes_state_input.tile_null', 'source_weather_draw_splashes_state_input.floor_null', 'source_weather_draw_splashes_state_input.liquid_drop_null', 'source_weather_draw_splashes_state_input.liquid_drop', 'source_weather_draw_splashes_state_input.floor_solid', 'source_weather_draw_splashes_state_input.map_color_null', 'source_weather_draw_splashes_state_input.map_color', 'source_weather_draw_splashes_state_input.rect_throws', 'source_weather_draw_splashes_state_input.line_throws', 'source_weather_draw_splashes_state_input.prior_r1', 'source_weather_draw_splashes_state_input.prior_r2', 'source_weather_draw_splashes_state_input.prior_c1', 'source_weather_draw_splashes_state_result.ops', 'source_weather_draw_splashes_state_result.particles', 'source_weather_draw_splashes_state_result.total', 'source_weather_draw_splashes_state_result.r1', 'source_weather_draw_splashes_state_result.r2', 'source_weather_draw_splashes_state_result.rect_count', 'source_weather_draw_splashes_state_result.line_count', 'source_weather_draw_splashes_state_result.rand_draws', 'source_weather_draw_splashes_state_result.loop_truncated', 'source_weather_draw_splashes_state_result.seed_applied', 'source_weather_draw_splashes_state_result.t', 'source_weather_draw_splashes_state_result.c1', 'source_weather_draw_splashes_state_result.thrown_error', 'source_weather_draw_splashes_state_result.thrown_stage']


class C08WeatherDrawSplashesTests(unittest.TestCase):
    def test_c08_weather_draw_splashes_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.drawSplashes(TextureRegion[],float,float,float,float,float,float,Color,Liquid)', ledger['N2961']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2961']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_draw_splashes_state', ledger['N2961']['godot_owner'])
        self.assertIn('/root/C08WeatherDrawSplashesProof', ledger['N2961']['runtime_proof'])
        for name in ['test_c08_weather_draw_splashes_registration', 'test_all_c08_weather_draw_splashes_input_evidence_is_exact', 'test_weather_draw_splashes_state', 'test_reference_graph_and_actual_c08_weather_draw_splashes']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2961']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_splashes_state'))
        self.assertTrue(ledger['N2961']['deferred_exprs'])
        self.assertTrue(any('owned shared' in d.lower() for d in ledger['N2961']['deferred_exprs']))

    def test_all_c08_weather_draw_splashes_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_splashes_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2961']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_draw_splashes_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_draw_splashes_state(', state)
        self.assertLess(state.index('static func source_weather_draw_rain_state('), state.index('static func source_weather_draw_splashes_state('))
        self.assertLess(state.index('static func source_weather_draw_splashes_state('), state.index('static func source_weather_draw_noise_layers_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_draw_splashes(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherDrawSplashesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_DRAW_SPLASHES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
