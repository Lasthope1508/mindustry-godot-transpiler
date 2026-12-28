import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererTakeMapScreenshotProof.gd'

PROOF_KEYS = ['full_success_order', 'memory_guard_desktop_mobile', 'guard_show_info_throw_no_catch', 'frame_buffer_begin_draw_throws_stuck', 'flush_pixels_end_dispose_throws', 'catch_log_show_exception_finally', 'lambda_alpha_pixmap_file_post', 'lambda_throws_partial_and_uninvoked']

EXPECTED_EXPRS = ['    public void takeMapScreenshot(){', '        int w = world.width() * tilesize, h = world.height() * tilesize;', '        int memory = w * h * 4 / 1024 / 1024;', '        if(Vars.checkScreenshotMemory && memory >= (mobile ? 65 : 120)){', '            ui.showInfo("@screenshot.invalid");', '            Lod.disable = true;', '            FrameBuffer buffer = new FrameBuffer(w, h);', '            drawWeather = false;', '            float vpW = camera.width, vpH = camera.height, px = camera.position.x, py = camera.position.y;', '            disableUI = true;', '            camera.width = w;', '            camera.height = h;', '            camera.position.x = w / 2f + tilesize / 2f;', '            camera.position.y = h / 2f + tilesize / 2f;', '            draw();', '            byte[] lines = ScreenUtils.getFrameBufferPixels(0, 0, w, h, true);', '            disableUI = false;', '            camera.width = vpW;', '            camera.height = vpH;', '            camera.position.set(px, py);', '            drawWeather = true;', '            buffer.dispose();', '                for(int i = 0; i < lines.length; i += 4){', '                    lines[i + 3] = (byte)255;', '                Pixmap fullPixmap = new Pixmap(w, h);', '                Buffers.copy(lines, 0, fullPixmap.pixels, lines.length);', '                Fi file = screenshotDirectory.child("screenshot-" + Time.millis() + ".png");', '                PixmapIO.writePng(file, fullPixmap);', '                fullPixmap.dispose();', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', '            Vars.ui.showException("@screenshot.error", e);', '            Lod.disable = false;']

DEFERRED_EXPRS = ['            return;', '        try{', '            buffer.begin(Color.clear);', '            Draw.flush();', '            buffer.end();', '            mainExecutor.submit(() -> {', '            });', '        }catch(Throwable e){', '            Log.err(e);', '        }finally{', '    }']

INPUT_SYMBOLS = ['source_renderer_take_map_screenshot_state_input.world_width', 'source_renderer_take_map_screenshot_state_input.world_height', 'source_renderer_take_map_screenshot_state_input.tilesize', 'source_renderer_take_map_screenshot_state_input.check_screenshot_memory', 'source_renderer_take_map_screenshot_state_input.mobile', 'source_renderer_take_map_screenshot_state_input.show_info_throws', 'source_renderer_take_map_screenshot_state_input.prior_lod_disable', 'source_renderer_take_map_screenshot_state_input.prior_draw_weather', 'source_renderer_take_map_screenshot_state_input.prior_disable_ui', 'source_renderer_take_map_screenshot_state_input.camera_width', 'source_renderer_take_map_screenshot_state_input.camera_height', 'source_renderer_take_map_screenshot_state_input.camera_position_x', 'source_renderer_take_map_screenshot_state_input.camera_position_y', 'source_renderer_take_map_screenshot_state_input.frame_buffer_throws', 'source_renderer_take_map_screenshot_state_input.buffer_begin_throws', 'source_renderer_take_map_screenshot_state_input.draw_throws', 'source_renderer_take_map_screenshot_state_input.draw_flush_throws', 'source_renderer_take_map_screenshot_state_input.pixels_throws', 'source_renderer_take_map_screenshot_state_input.lines', 'source_renderer_take_map_screenshot_state_input.buffer_end_throws', 'source_renderer_take_map_screenshot_state_input.buffer_dispose_throws', 'source_renderer_take_map_screenshot_state_input.submit_throws', 'source_renderer_take_map_screenshot_state_input.invoke_submit', 'source_renderer_take_map_screenshot_state_input.pixmap_throws', 'source_renderer_take_map_screenshot_state_input.buffers_copy_throws', 'source_renderer_take_map_screenshot_state_input.screenshot_directory', 'source_renderer_take_map_screenshot_state_input.time_millis', 'source_renderer_take_map_screenshot_state_input.write_png_throws', 'source_renderer_take_map_screenshot_state_input.pixmap_dispose_throws', 'source_renderer_take_map_screenshot_state_input.post_throws', 'source_renderer_take_map_screenshot_state_input.invoke_post', 'source_renderer_take_map_screenshot_state_input.bundle_screenshot_format', 'source_renderer_take_map_screenshot_state_input.show_info_fade_throws', 'source_renderer_take_map_screenshot_state_input.log_err_throws', 'source_renderer_take_map_screenshot_state_input.show_exception_throws', 'source_renderer_take_map_screenshot_state_result.ops', 'source_renderer_take_map_screenshot_state_result.w', 'source_renderer_take_map_screenshot_state_result.h', 'source_renderer_take_map_screenshot_state_result.memory', 'source_renderer_take_map_screenshot_state_result.returned_early', 'source_renderer_take_map_screenshot_state_result.lod_disable', 'source_renderer_take_map_screenshot_state_result.draw_weather', 'source_renderer_take_map_screenshot_state_result.disable_ui', 'source_renderer_take_map_screenshot_state_result.camera_width', 'source_renderer_take_map_screenshot_state_result.camera_height', 'source_renderer_take_map_screenshot_state_result.camera_position_x', 'source_renderer_take_map_screenshot_state_result.camera_position_y', 'source_renderer_take_map_screenshot_state_result.buffer_disposed', 'source_renderer_take_map_screenshot_state_result.submitted', 'source_renderer_take_map_screenshot_state_result.lambda_result', 'source_renderer_take_map_screenshot_state_result.post_result', 'source_renderer_take_map_screenshot_state_result.caught_stage', 'source_renderer_take_map_screenshot_state_result.thrown_error', 'source_renderer_take_map_screenshot_state_result.thrown_stage']


class C08RendererTakeMapScreenshotTests(unittest.TestCase):
    def test_c08_renderer_take_map_screenshot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.takeMapScreenshot()', ledger['N2946']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2946']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_take_map_screenshot_state', ledger['N2946']['godot_owner'])
        self.assertIn('/root/C08RendererTakeMapScreenshotProof', ledger['N2946']['runtime_proof'])
        for name in ['test_c08_renderer_take_map_screenshot_registration', 'test_all_c08_renderer_take_map_screenshot_input_evidence_is_exact', 'test_renderer_take_map_screenshot_state', 'test_reference_graph_and_actual_c08_renderer_take_map_screenshot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2946']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_take_map_screenshot_state'))
        self.assertTrue(ledger['N2946']['deferred_exprs'])

    def test_all_c08_renderer_take_map_screenshot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_take_map_screenshot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2946']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2946']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_take_map_screenshot_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_take_map_screenshot_state(', state)
        self.assertLess(state.index('static func source_renderer_show_launch_state('), state.index('static func source_renderer_take_map_screenshot_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_take_map_screenshot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererTakeMapScreenshotProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08RENDERER_TAKE_MAP_SCREENSHOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
