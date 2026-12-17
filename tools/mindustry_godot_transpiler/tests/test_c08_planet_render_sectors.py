import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetRenderSectorsProof.gd'

PROOF_KEYS = ['planet_render_sectors_renderer_absent', 'planet_render_sectors_renderer_present_order', 'planet_render_sectors_null_tile_zero_target', 'planet_render_sectors_tile_target_sub_rotate', 'planet_render_sectors_mouse_lerp_value', 'planet_render_sectors_uniforms_order', 'planet_render_sectors_scaled_radius', 'planet_render_sectors_keys']

EXPECTED_EXPRS = ['    public void renderSectors(VertexBatch3D batch, Camera3D cam, PlanetParams params){', '        batch.proj().mul(getTransform(mat));', '        if(params.renderer != null){', '            params.renderer.renderSectors(this);', '        float scaledOutlineRad = outlineRad * radius;', '        Vec3 tile = intersect(cam.getMouseRay(), scaledOutlineRad);', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', '        shader.bind();', '        shader.setUniformMatrix4("u_proj", cam.combined.val);', '        shader.setUniformMatrix4("u_trans", getTransform(mat).val);', '        shader.apply();', '        mesh.render(shader, Gl.lines);']

INPUT_SYMBOLS = ['source_planet_render_sectors_state_input.renderer_present', 'source_planet_render_sectors_state_input.outline_rad', 'source_planet_render_sectors_state_input.radius', 'source_planet_render_sectors_state_input.tile', 'source_planet_render_sectors_state_input.position', 'source_planet_render_sectors_state_input.rotation', 'source_planet_render_sectors_state_input.mouse', 'source_planet_render_sectors_state_input.cam_combined', 'source_planet_render_sectors_state_input.transform_val', 'source_planet_render_sectors_state_result.ops', 'source_planet_render_sectors_state_result.scaled_outline_rad', 'source_planet_render_sectors_state_result.mouse', 'source_planet_render_sectors_state_result.mouse_target', 'source_planet_render_sectors_state_result.get_transform_calls']


class C08PlanetRenderSectorsTests(unittest.TestCase):
    def test_c08_planet_render_sectors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams)', ledger['N2827']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2827']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_render_sectors_state', ledger['N2827']['godot_owner'])
        self.assertIn('/root/C08PlanetRenderSectorsProof', ledger['N2827']['runtime_proof'])
        for name in ['test_c08_planet_render_sectors_registration', 'test_all_c08_planet_render_sectors_input_evidence_is_exact', 'test_planet_render_sectors_state', 'test_reference_graph_and_actual_c08_planet_render_sectors']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2827']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_render_sectors_state'))
        self.assertTrue(ledger['N2827']['deferred_exprs'])

    def test_all_c08_planet_render_sectors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_render_sectors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2827']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_render_sectors_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_render_sectors_state(renderer_present: bool, outline_rad: float, radius: float, tile: Variant, position: Vector3, rotation: float, mouse: Vector3, cam_combined: Array, transform_val: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_planet_fill_state("),
            state.index("static func source_planet_render_sectors_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_render_sectors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetRenderSectorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_RENDER_SECTORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
