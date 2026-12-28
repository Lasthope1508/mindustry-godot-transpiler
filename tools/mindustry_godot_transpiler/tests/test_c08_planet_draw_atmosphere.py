import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetDrawAtmosphereProof.gd'

PROOF_KEYS = ['full_sequence_ops_in_order', 'final_state_restored', 'shader_null_npe_after_gl_change', 'cam_null_assigned_then_apply_npe', 'atmosphere_null_render_npe_stuck', 'bind_throws_cuts_rest_stuck', 'apply_throws_no_render_stuck', 'render_throws_no_restore_stuck']

EXPECTED_EXPRS = ['    public void drawAtmosphere(Mesh atmosphere, Camera3D cam){', '        //atmosphere does not contribute to depth buffer', '        Gl.depthMask(false);', '        Blending.additive.apply();', '        Shaders.atmosphere.camera = cam;', '        Shaders.atmosphere.planet = this;', '        Shaders.atmosphere.bind();', '        Shaders.atmosphere.apply();', '        atmosphere.render(Shaders.atmosphere, Gl.triangles);', '        Blending.normal.apply();', '        Gl.depthMask(true);']

INPUT_SYMBOLS = ['source_planet_draw_atmosphere_state_input.atmosphere', 'source_planet_draw_atmosphere_state_input.cam', 'source_planet_draw_atmosphere_state_input.planet', 'source_planet_draw_atmosphere_state_input.shader_present', 'source_planet_draw_atmosphere_state_input.prior_shader_camera', 'source_planet_draw_atmosphere_state_input.prior_shader_planet', 'source_planet_draw_atmosphere_state_input.prior_depth_mask', 'source_planet_draw_atmosphere_state_input.prior_blending', 'source_planet_draw_atmosphere_state_input.bind_throws', 'source_planet_draw_atmosphere_state_input.apply_throws', 'source_planet_draw_atmosphere_state_input.render_throws', 'source_planet_draw_atmosphere_state_result.ops', 'source_planet_draw_atmosphere_state_result.depth_mask', 'source_planet_draw_atmosphere_state_result.blending', 'source_planet_draw_atmosphere_state_result.shader_camera', 'source_planet_draw_atmosphere_state_result.shader_planet', 'source_planet_draw_atmosphere_state_result.render_called', 'source_planet_draw_atmosphere_state_result.thrown_error', 'source_planet_draw_atmosphere_state_result.thrown_stage']


class C08PlanetDrawAtmosphereTests(unittest.TestCase):
    def test_c08_planet_draw_atmosphere_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.drawAtmosphere(Mesh,Camera3D)', ledger['N2951']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2951']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_atmosphere_state', ledger['N2951']['godot_owner'])
        self.assertIn('/root/C08PlanetDrawAtmosphereProof', ledger['N2951']['runtime_proof'])
        for name in ['test_c08_planet_draw_atmosphere_registration', 'test_all_c08_planet_draw_atmosphere_input_evidence_is_exact', 'test_planet_draw_atmosphere_state', 'test_reference_graph_and_actual_c08_planet_draw_atmosphere']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2951']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_atmosphere_state'))
        self.assertTrue(ledger['N2951']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2951']['deferred_exprs']))
        mirror = json.loads((generated / 'source_modules/type_api_contracts.json').read_text(encoding='utf-8'))['contracts']
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_atmosphere_state', mirror)

    def test_all_c08_planet_draw_atmosphere_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_atmosphere_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2951']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_draw_atmosphere_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_draw_atmosphere_state(', state)
        self.assertLess(state.index('static func source_planet_draw_state('), state.index('static func source_planet_draw_atmosphere_state('))
        self.assertLess(state.index('static func source_planet_draw_atmosphere_state('), state.index('static func source_planet_draw_clouds_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_draw_atmosphere(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetDrawAtmosphereProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_DRAW_ATMOSPHERE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
