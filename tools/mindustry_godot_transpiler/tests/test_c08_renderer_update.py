import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererUpdateProof.gd'

PROOF_KEYS = ['menu_success_order_settings', 'cutscene_lerp_dest_snap', 'settings_defaults_and_throw_partial', 'launch_land_paused_end', 'shake_draw_sub_and_else_zero', 'draw_pixelate_throws_stuck_offset', 'gl_error_switch_and_gate', 'stage_throws_perf_not_ended']

EXPECTED_EXPRS = ['        PerfCounter.render.begin();', '        Color.white.set(1f, 1f, 1f, 1f);', '        float baseTarget = targetscale;', '        if(control.input.logicCutscene){', '            baseTarget = Mathf.lerp(minZoom, maxZoom, control.input.logicCutsceneZoom);', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', '        camerascale = Mathf.lerpDelta(camerascale, dest, 0.1f);', '        if(Mathf.equal(camerascale, dest, 0.001f)) camerascale = dest;', '        unitLaserOpacity = settings.getInt("unitlaseropacity") / 100f;', '        laserOpacity = settings.getInt("lasersopacity") / 100f;', '        bridgeOpacity = settings.getInt("bridgeopacity") / 100f;', '        animateShields = settings.getBool("animatedshields");', '        animateWater = settings.getBool("animatedwater");', '        drawStatus = settings.getBool("blockstatus");', '        enableEffects = settings.getBool("effects");', '        drawDisplays = !settings.getBool("hidedisplays");', '        maxZoomInGame = settings.getFloat("maxzoomingamemultiplier", 1) * maxZoom;', '        minZoomInGame = minZoom / settings.getFloat("minzoomingamemultiplier", 1);', '        drawLight = settings.getBool("drawlight", true);', '        showPings = settings.getBool("showpings", true);', '        showOtherBuildPlans = settings.getBool("showotherbuildplans", true);', '        pixelate = settings.getBool("pixelate");', '        if(launchAnimator == null) landTime = 0f;', '        if(landTime > 0){', '            if(!state.isPaused()) launchAnimator.updateLaunch();', '            weatherAlpha = 0f;', '            camerascale = launchAnimator.zoomLaunch();', '            if(!state.isPaused()) landTime -= Time.delta;', '            weatherAlpha = Mathf.lerpDelta(weatherAlpha, 1f, 0.08f);', '        if(launchAnimator != null && landTime <= 0f){', '            launchAnimator.endLaunch();', '            launchAnimator = null;', '        camera.width = graphics.getWidth() / camerascale;', '        camera.height = graphics.getHeight() / camerascale;', '        Lod.update();', '        if(state.isMenu()){', '            landTime = 0f;', '            graphics.clear(Color.black);', '            minimap.update();', '            if(shakeTime > 0){', '                float intensity = shakeIntensity * (settings.getInt("screenshake", 4) / 4f) * 0.75f;', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', '                camera.position.add(camShakeOffset);', '                shakeIntensity -= shakeReduction * Time.delta;', '                shakeTime -= Time.delta;', '                shakeIntensity = Mathf.clamp(shakeIntensity, 0f, 100f);', '                camShakeOffset.setZero();', '                shakeIntensity = 0f;', '            if(renderer.pixelate){', '                pixelator.drawPixelate();', '            camera.position.sub(camShakeOffset);', '        if(glErrors < maxGlErrors && graphics.getFrameId() % 10 == 0){', '            int error = Gl.getError();', '            if(error != Gl.noError){', '                String message = switch(error){', '                    case Gl.invalidValue -> "invalid value";', '                    case Gl.invalidOperation -> "invalid operation";', '                    case Gl.invalidFramebufferOperation -> "invalid framebuffer operation";', '                    case Gl.invalidEnum -> "invalid enum";', '                    case Gl.outOfMemory -> "out of memory";', '                    default -> "unknown error (" + error + ")";', '                Log.err("[GL] Error: @", message);', '                glErrors ++;', '        PerfCounter.render.end();']

DEFERRED_EXPRS = ['    public void update(){', '        }', '        }else{', '            }else{', '                draw();', '            }', '        }', '    }', '    @Override']

INPUT_SYMBOLS = ['source_renderer_update_state_input.targetscale', 'source_renderer_update_state_input.camerascale', 'source_renderer_update_state_input.logic_cutscene', 'source_renderer_update_state_input.logic_cutscene_zoom', 'source_renderer_update_state_input.min_zoom', 'source_renderer_update_state_input.max_zoom', 'source_renderer_update_state_input.min_zoom_in_game', 'source_renderer_update_state_input.max_zoom_in_game', 'source_renderer_update_state_input.scl', 'source_renderer_update_state_input.debug_scale', 'source_renderer_update_state_input.delta', 'source_renderer_update_state_input.settings', 'source_renderer_update_state_input.settings_throw_key', 'source_renderer_update_state_input.prior_fields', 'source_renderer_update_state_input.launch_animator_present', 'source_renderer_update_state_input.land_time', 'source_renderer_update_state_input.weather_alpha', 'source_renderer_update_state_input.paused', 'source_renderer_update_state_input.zoom_launch', 'source_renderer_update_state_input.update_launch_throws', 'source_renderer_update_state_input.zoom_launch_throws', 'source_renderer_update_state_input.end_launch_throws', 'source_renderer_update_state_input.graphics_width', 'source_renderer_update_state_input.graphics_height', 'source_renderer_update_state_input.prior_camera_width', 'source_renderer_update_state_input.prior_camera_height', 'source_renderer_update_state_input.lod_throws', 'source_renderer_update_state_input.is_menu', 'source_renderer_update_state_input.clear_throws', 'source_renderer_update_state_input.minimap_throws', 'source_renderer_update_state_input.shake_time', 'source_renderer_update_state_input.shake_intensity', 'source_renderer_update_state_input.shake_reduction', 'source_renderer_update_state_input.random_direction_x', 'source_renderer_update_state_input.random_direction_y', 'source_renderer_update_state_input.random_intensity', 'source_renderer_update_state_input.camera_position_x', 'source_renderer_update_state_input.camera_position_y', 'source_renderer_update_state_input.cam_shake_offset_x', 'source_renderer_update_state_input.cam_shake_offset_y', 'source_renderer_update_state_input.pixelate_draw_throws', 'source_renderer_update_state_input.draw_throws', 'source_renderer_update_state_input.gl_errors', 'source_renderer_update_state_input.frame_id', 'source_renderer_update_state_input.gl_error', 'source_renderer_update_state_input.gl_get_error_throws', 'source_renderer_update_state_input.log_err_throws', 'source_renderer_update_state_input.perf_begin_throws', 'source_renderer_update_state_result.ops', 'source_renderer_update_state_result.base_target', 'source_renderer_update_state_result.dest', 'source_renderer_update_state_result.camerascale', 'source_renderer_update_state_result.fields', 'source_renderer_update_state_result.weather_alpha', 'source_renderer_update_state_result.land_time', 'source_renderer_update_state_result.launch_animator_present', 'source_renderer_update_state_result.camera_width', 'source_renderer_update_state_result.camera_height', 'source_renderer_update_state_result.camera_position_x', 'source_renderer_update_state_result.camera_position_y', 'source_renderer_update_state_result.cam_shake_offset_x', 'source_renderer_update_state_result.cam_shake_offset_y', 'source_renderer_update_state_result.shake_time', 'source_renderer_update_state_result.shake_intensity', 'source_renderer_update_state_result.gl_errors', 'source_renderer_update_state_result.gl_message', 'source_renderer_update_state_result.perf_ended', 'source_renderer_update_state_result.thrown_stage']


class C08RendererUpdateTests(unittest.TestCase):
    def test_c08_renderer_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.update()', ledger['N2948']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2948']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_update_state', ledger['N2948']['godot_owner'])
        self.assertIn('/root/C08RendererUpdateProof', ledger['N2948']['runtime_proof'])
        for name in ['test_c08_renderer_update_registration', 'test_all_c08_renderer_update_input_evidence_is_exact', 'test_renderer_update_state', 'test_reference_graph_and_actual_c08_renderer_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2948']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_update_state'))
        self.assertTrue(ledger['N2948']['deferred_exprs'])

    def test_all_c08_renderer_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2948']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2948']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_update_state(', state)
        self.assertLess(state.index('static func source_renderer_update_state('), state.index('static func source_renderer_update_all_darkness_state('))
        self.assertLess(state.index('static func source_renderer_get_fluid_frames_state('), state.index('static func source_renderer_update_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08RENDERER_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
