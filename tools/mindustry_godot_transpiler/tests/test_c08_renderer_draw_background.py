import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererDrawBackgroundProof.gd'

PROOF_KEYS = ['texture_loaded_scroll_rect_planet_custom_order', 'texture_guard_short_circuit_skybox', 'invalid_file_early_return', 'load_finish_get_throws_stages', 'scroll_zero_speed_and_wrap_sign', 'planet_buffer_create_resize_params', 'custom_callback_legs', 'stage_throws_cut_later']

EXPECTED_EXPRS = ['    protected void drawBackground(){', '        if(state.rules.backgroundTexture != null && (state.rules.planetBackground == null || !state.rules.planetBackground.drawSkybox)){', '            if(!assets.isLoaded(state.rules.backgroundTexture, Texture.class)){', '                var file = assets.getFileHandleResolver().resolve(state.rules.backgroundTexture);', '                if(!file.exists() || !file.extEquals("png")){', '                var desc = assets.load(state.rules.backgroundTexture, Texture.class, new TextureParameter(){{', '                    wrapU = wrapV = TextureWrap.mirroredRepeat;', '                    magFilter = minFilter = TextureFilter.linear;', '                }});', '                assets.finishLoadingAsset(desc);', '            Texture tex = assets.get(state.rules.backgroundTexture, Texture.class);', '            Tmp.tr1.set(tex);', '            Tmp.tr1.u = 0f;', '            Tmp.tr1.v = 0f;', '            float ratio = camera.width / camera.height;', '            float size = state.rules.backgroundScl;', '            Tmp.tr1.u2 = size;', '            Tmp.tr1.v2 = size / ratio;', '            float sx = 0f, sy = 0f;', '            if(!Mathf.zero(state.rules.backgroundSpeed)){', '                sx = (camera.position.x) / state.rules.backgroundSpeed;', '                sy = (camera.position.y) / state.rules.backgroundSpeed;', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', '            Draw.rect(Tmp.tr1, camera.position.x, camera.position.y, camera.width, camera.height);', '        if(state.rules.planetBackground != null){', '            int size = Math.max(graphics.getWidth(), graphics.getHeight());', '            boolean resized = false;', '            if(backgroundBuffer == null){', '                resized = true;', '                backgroundBuffer = new FrameBuffer(size, size);', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', '                backgroundBuffer.begin(Color.clear);', '                var params = state.rules.planetBackground;', '                params.viewW = size;', '                params.viewH = size;', '                params.alwaysDrawAtmosphere = true;', '                params.drawUi = false;', '                planets.render(params);', '                backgroundBuffer.end();', '            float drawSize = Math.max(camera.width, camera.height);', '            Draw.rect(Draw.wrap(backgroundBuffer.getTexture()), camera.position.x, camera.position.y, drawSize, -drawSize);', '        if(state.rules.customBackgroundCallback != null && customBackgrounds.containsKey(state.rules.customBackgroundCallback)){', '            customBackgrounds.get(state.rules.customBackgroundCallback).run();']

DEFERRED_EXPRS = ['                    return;', '                }', '            }', '        }', '    }']

INPUT_SYMBOLS = ['source_renderer_draw_background_state_input.background_texture', 'source_renderer_draw_background_state_input.planet_background_present', 'source_renderer_draw_background_state_input.draw_skybox', 'source_renderer_draw_background_state_input.assets_loaded', 'source_renderer_draw_background_state_input.is_loaded_throws', 'source_renderer_draw_background_state_input.resolve_throws', 'source_renderer_draw_background_state_input.file_exists', 'source_renderer_draw_background_state_input.file_exists_throws', 'source_renderer_draw_background_state_input.file_ext', 'source_renderer_draw_background_state_input.file_ext_throws', 'source_renderer_draw_background_state_input.assets_load_throws', 'source_renderer_draw_background_state_input.finish_loading_throws', 'source_renderer_draw_background_state_input.assets_get_throws', 'source_renderer_draw_background_state_input.texture_present', 'source_renderer_draw_background_state_input.texture_width', 'source_renderer_draw_background_state_input.texture_height', 'source_renderer_draw_background_state_input.prior_tr1', 'source_renderer_draw_background_state_input.camera_width', 'source_renderer_draw_background_state_input.camera_height', 'source_renderer_draw_background_state_input.camera_position_x', 'source_renderer_draw_background_state_input.camera_position_y', 'source_renderer_draw_background_state_input.background_scl', 'source_renderer_draw_background_state_input.background_speed', 'source_renderer_draw_background_state_input.background_offset_x', 'source_renderer_draw_background_state_input.background_offset_y', 'source_renderer_draw_background_state_input.rect_texture_throws', 'source_renderer_draw_background_state_input.graphics_width', 'source_renderer_draw_background_state_input.graphics_height', 'source_renderer_draw_background_state_input.background_buffer_present', 'source_renderer_draw_background_state_input.prior_buffer_width', 'source_renderer_draw_background_state_input.prior_buffer_height', 'source_renderer_draw_background_state_input.frame_buffer_throws', 'source_renderer_draw_background_state_input.resize_check_throws', 'source_renderer_draw_background_state_input.buffer_begin_throws', 'source_renderer_draw_background_state_input.prior_params', 'source_renderer_draw_background_state_input.planets_render_throws', 'source_renderer_draw_background_state_input.buffer_end_throws', 'source_renderer_draw_background_state_input.buffer_texture_present', 'source_renderer_draw_background_state_input.rect_planet_throws', 'source_renderer_draw_background_state_input.custom_background_callback', 'source_renderer_draw_background_state_input.custom_backgrounds', 'source_renderer_draw_background_state_input.custom_run_throws', 'source_renderer_draw_background_state_result.ops', 'source_renderer_draw_background_state_result.returned_early', 'source_renderer_draw_background_state_result.tr1', 'source_renderer_draw_background_state_result.ratio', 'source_renderer_draw_background_state_result.scroll_x', 'source_renderer_draw_background_state_result.scroll_y', 'source_renderer_draw_background_state_result.background_buffer_present', 'source_renderer_draw_background_state_result.background_buffer_width', 'source_renderer_draw_background_state_result.background_buffer_height', 'source_renderer_draw_background_state_result.params', 'source_renderer_draw_background_state_result.draw_size', 'source_renderer_draw_background_state_result.custom_ran', 'source_renderer_draw_background_state_result.thrown_stage']


class C08RendererDrawBackgroundTests(unittest.TestCase):
    def test_c08_renderer_draw_background_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.drawBackground()', ledger['N2949']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2949']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_draw_background_state', ledger['N2949']['godot_owner'])
        self.assertIn('/root/C08RendererDrawBackgroundProof', ledger['N2949']['runtime_proof'])
        for name in ['test_c08_renderer_draw_background_registration', 'test_all_c08_renderer_draw_background_input_evidence_is_exact', 'test_renderer_draw_background_state', 'test_reference_graph_and_actual_c08_renderer_draw_background']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2949']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_draw_background_state'))
        self.assertTrue(ledger['N2949']['deferred_exprs'])

    def test_all_c08_renderer_draw_background_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_draw_background_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2949']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2949']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_draw_background_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_draw_background_state(', state)
        self.assertLess(state.index('static func source_renderer_toggle_bloom_state('), state.index('static func source_renderer_draw_background_state('))
        self.assertLess(state.index('static func source_renderer_draw_background_state('), state.index('static func source_renderer_scale_camera_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_draw_background(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererDrawBackgroundProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08RENDERER_DRAW_BACKGROUND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
