import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererDrawProof.gd'

PROOF_KEYS = ['full_success_order_layers', 'nan_position_short_circuit', 'gates_pixelate_env_light_darkness', 'bloom_settings_and_absent', 'shields_range_and_lambda_end_throw', 'markers_scale_factor_world_only', 'space_lambda_vs_global_z_asymmetry', 'stage_throws_cut_registration']

EXPECTED_EXPRS = ['    public void draw(){', '        Events.fire(Trigger.preDraw);', '        MapPreviewLoader.checkPreviews();', '        camera.update();', '        if(Float.isNaN(camera.position.x) || Float.isNaN(camera.position.y)){', '            camera.position.set(player);', '        graphics.clear(clearColor);', '        if(animateWater || animateShields){', '            effectBuffer.resize(graphics.getWidth(), graphics.getHeight());', '        Draw.proj(camera);', '        blocks.checkChanges();', '        blocks.processBlocks();', '        Draw.sort(true);', '        Events.fire(Trigger.draw);', '        if(renderer.pixelate){', '            pixelator.register();', '        Draw.draw(Layer.background, this::drawBackground);', '        Draw.draw(Layer.floor, blocks.floor::drawFloor);', '        Draw.draw(Layer.block - 1, blocks::drawShadows);', '        Draw.draw(Layer.block - 0.09f, () -> {', '            blocks.floor.beginDraw();', '            blocks.floor.drawLayer(CacheLayer.walls);', '        Draw.drawRange(Layer.blockBuilding, () -> Draw.shader(Shaders.blockbuild, true), Draw::shader);', '        for(var renderer : envRenderers){', '            if((renderer.env & state.rules.env) == renderer.env){', '                renderer.renderer.run();', '        if(state.rules.lighting && drawLight){', '            Draw.draw(Layer.light, lights::draw);', '        if(enableDarkness){', '            Draw.draw(Layer.darkness, blocks::drawDarkness);', '        if(bloom != null){', '            bloom.resize(graphics.getWidth(), graphics.getHeight());', '            bloom.setBloomIntensity(settings.getInt("bloomintensity", 6) / 4f + 1f);', '            bloom.blurPasses = settings.getInt("bloomblur", 1);', '            Draw.draw(Layer.bullet - 0.02f, bloom::capture);', '            Draw.draw(Layer.effect + 0.02f, bloom::render);', '        control.input.drawCommanded();', '        Draw.draw(Layer.plans, overlays::drawBottom);', '        if(animateShields && Shaders.shield != null){', '            Draw.drawRange(Layer.shields, 1f, () -> effectBuffer.begin(Color.clear), () -> {', '                effectBuffer.end();', '                effectBuffer.blit(Shaders.shield);', '            Draw.drawRange(Layer.buildBeam, 1f, () -> effectBuffer.begin(Color.clear), () -> {', '                effectBuffer.blit(Shaders.buildBeam);', '        float scaleFactor = 4f / renderer.getDisplayScale();', '        state.rules.objectives.eachRunning(obj -> {', '            for(var marker : obj.markers){', '                if(marker.world){', '                    marker.draw(marker.autoscale ? scaleFactor : 1);', '        for(var marker : state.markers){', '            if(marker.world){', '                marker.draw(marker.autoscale ? scaleFactor : 1);', '        Draw.draw(Layer.overlayUI, overlays::drawTop);', '        if(state.rules.fog) Draw.draw(Layer.fogOfWar, fog::drawFog);', '        Draw.draw(Layer.space, () -> {', '            if(launchAnimator == null || landTime <= 0f) return;', '            launchAnimator.drawLaunch();', '        if(launchAnimator != null){', '            Draw.z(Layer.space);', '            launchAnimator.drawLaunchGlobalZ();', '        Events.fire(Trigger.drawOver);', '        blocks.drawBlocks();', '        Groups.draw.draw(Drawc::draw);', '        if(settings.getBool("drawhitboxes")){', '            DebugCollisionRenderer.draw();', '        Draw.flush();', '        Draw.sort(false);', '        Events.fire(Trigger.postDraw);']

DEFERRED_EXPRS = ['        Draw.reset();', '            Draw.reset();', '        });', '            });', '                }', '            }', '        }', '    }']

INPUT_SYMBOLS = ['source_renderer_draw_state_input.throw_stage', 'source_renderer_draw_state_input.camera_position_x', 'source_renderer_draw_state_input.camera_position_y', 'source_renderer_draw_state_input.player_x', 'source_renderer_draw_state_input.player_y', 'source_renderer_draw_state_input.clear_color', 'source_renderer_draw_state_input.animate_water', 'source_renderer_draw_state_input.animate_shields', 'source_renderer_draw_state_input.graphics_width', 'source_renderer_draw_state_input.graphics_height', 'source_renderer_draw_state_input.pixelate', 'source_renderer_draw_state_input.env_renderers', 'source_renderer_draw_state_input.rules_env', 'source_renderer_draw_state_input.lighting', 'source_renderer_draw_state_input.draw_light', 'source_renderer_draw_state_input.enable_darkness', 'source_renderer_draw_state_input.bloom_present', 'source_renderer_draw_state_input.settings', 'source_renderer_draw_state_input.prior_bloom_blur_passes', 'source_renderer_draw_state_input.shield_shader_present', 'source_renderer_draw_state_input.camerascale', 'source_renderer_draw_state_input.objective_markers', 'source_renderer_draw_state_input.state_markers', 'source_renderer_draw_state_input.fog', 'source_renderer_draw_state_input.launch_animator_present', 'source_renderer_draw_state_input.land_time', 'source_renderer_draw_state_input.invoke_lambda', 'source_renderer_draw_state_input.lambda_throw_stage', 'source_renderer_draw_state_result.ops', 'source_renderer_draw_state_result.camera_position_x', 'source_renderer_draw_state_result.camera_position_y', 'source_renderer_draw_state_result.position_x_read', 'source_renderer_draw_state_result.position_y_read', 'source_renderer_draw_state_result.bloom_intensity', 'source_renderer_draw_state_result.bloom_blur_passes', 'source_renderer_draw_state_result.scale_factor', 'source_renderer_draw_state_result.marker_draws', 'source_renderer_draw_state_result.lambda_ops', 'source_renderer_draw_state_result.lambda_thrown_stage', 'source_renderer_draw_state_result.thrown_stage']


class C08RendererDrawTests(unittest.TestCase):
    def test_c08_renderer_draw_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.draw()', ledger['N2953']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2953']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_draw_state', ledger['N2953']['godot_owner'])
        self.assertIn('/root/C08RendererDrawProof', ledger['N2953']['runtime_proof'])
        for name in ['test_c08_renderer_draw_registration', 'test_all_c08_renderer_draw_input_evidence_is_exact', 'test_renderer_draw_state', 'test_reference_graph_and_actual_c08_renderer_draw']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2953']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_draw_state'))
        self.assertTrue(ledger['N2953']['deferred_exprs'])

    def test_all_c08_renderer_draw_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_draw_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2953']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2953']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_draw_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_draw_state(', state)
        self.assertLess(state.index('static func source_renderer_toggle_bloom_state('), state.index('static func source_renderer_draw_state('))
        self.assertLess(state.index('static func source_renderer_draw_state('), state.index('static func source_renderer_draw_background_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_draw(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererDrawProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08RENDERER_DRAW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
