import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererInitProof.gd'

PROOF_KEYS = ['full_order_and_registration', 'bloom_default_and_off', 'planets_settings_setup_env_throws', 'atlas_missing_partial_and_error_region', 'load_fluid_and_listener_throws', 'assets_load_throw_world_not_registered', 'lambdas_client_clouds_world', 'lambda_throws_and_unregistered']

EXPECTED_EXPRS = ['        planets = new PlanetRenderer();', '        if(settings.getBool("bloom", true)){', '            setupBloom();', '        EnvRenderers.init();', '        for(int i = 0; i < bubbles.length; i++) bubbles[i] = atlas.find("bubble-" + i);', '        for(int i = 0; i < splashes.length; i++) splashes[i] = atlas.find("splash-" + i);', '        loadFluidFrames();', '        Events.on(ClientLoadEvent.class, e -> {', '        assets.load("sprites/clouds.png", Texture.class).loaded = t -> {', '            t.setWrap(TextureWrap.repeat);', '            t.setFilter(TextureFilter.linear);', '        Events.on(WorldLoadEvent.class, e -> {', '            //reset background buffer on every world load, so it can be re-cached first render', '            if(backgroundBuffer != null){', '                backgroundBuffer.dispose();', '                backgroundBuffer = null;']

DEFERRED_EXPRS = ['    @Override', '    public void init(){', '            loadFluidFrames();', '        });', '    }']

INPUT_SYMBOLS = ['source_renderer_init_state_input.prior_planets', 'source_renderer_init_state_input.new_planets', 'source_renderer_init_state_input.planets_throws', 'source_renderer_init_state_input.bloom_setting', 'source_renderer_init_state_input.settings_throws', 'source_renderer_init_state_input.prior_bloom', 'source_renderer_init_state_input.bloom_after_setup', 'source_renderer_init_state_input.bloom_after_setup_throw', 'source_renderer_init_state_input.setup_bloom_throws', 'source_renderer_init_state_input.env_renderers_throws', 'source_renderer_init_state_input.atlas_regions', 'source_renderer_init_state_input.error_region', 'source_renderer_init_state_input.prior_bubbles', 'source_renderer_init_state_input.prior_splashes', 'source_renderer_init_state_input.prior_fluid_frames', 'source_renderer_init_state_input.fluid_frames_after_load', 'source_renderer_init_state_input.fluid_frames_after_load_throw', 'source_renderer_init_state_input.load_fluid_frames_throws', 'source_renderer_init_state_input.prior_client_listeners', 'source_renderer_init_state_input.client_listener_throws', 'source_renderer_init_state_input.assets_load_throws', 'source_renderer_init_state_input.prior_world_listeners', 'source_renderer_init_state_input.world_listener_throws', 'source_renderer_init_state_input.invoke_events', 'source_renderer_init_state_input.fluid_frames_after_reload', 'source_renderer_init_state_input.reload_fluid_frames_throws', 'source_renderer_init_state_input.texture_wrap_throws', 'source_renderer_init_state_input.texture_filter_throws', 'source_renderer_init_state_input.background_buffer', 'source_renderer_init_state_input.background_dispose_throws', 'source_renderer_init_state_result.ops', 'source_renderer_init_state_result.planets', 'source_renderer_init_state_result.bloom_setting_resolved', 'source_renderer_init_state_result.bloom', 'source_renderer_init_state_result.env_renderers_initialized', 'source_renderer_init_state_result.bubbles', 'source_renderer_init_state_result.splashes', 'source_renderer_init_state_result.fluid_frames', 'source_renderer_init_state_result.client_load_listeners', 'source_renderer_init_state_result.clouds_loaded_assigned', 'source_renderer_init_state_result.world_load_listeners', 'source_renderer_init_state_result.background_buffer', 'source_renderer_init_state_result.client_lambda_result', 'source_renderer_init_state_result.clouds_lambda_result', 'source_renderer_init_state_result.world_lambda_result', 'source_renderer_init_state_result.thrown_error', 'source_renderer_init_state_result.thrown_stage']


class C08RendererInitTests(unittest.TestCase):
    def test_c08_renderer_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.init()', ledger['N2945']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2945']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_init_state', ledger['N2945']['godot_owner'])
        self.assertIn('/root/C08RendererInitProof', ledger['N2945']['runtime_proof'])
        for name in ['test_c08_renderer_init_registration', 'test_all_c08_renderer_init_input_evidence_is_exact', 'test_renderer_init_state', 'test_reference_graph_and_actual_c08_renderer_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2945']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_init_state'))
        self.assertTrue(ledger['N2945']['deferred_exprs'])

    def test_all_c08_renderer_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2945']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2945']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_init_state(', state)
        self.assertLess(state.index('static func source_renderer_add_custom_background_state('), state.index('static func source_renderer_init_state('))
        self.assertLess(state.index('static func source_renderer_init_state('), state.index('static func source_renderer_load_fluid_frames_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08RENDERER_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
