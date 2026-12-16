import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererLoadFluidFramesProof.gd'

PROOF_KEYS = ['lf_liquid_then_gas_order', 'lf_frame_names_exact', 'lf_missing_uses_error_region', 'lf_missing_no_error_throws_partial', 'lf_zero_frames_empty_rows', 'lf_negative_frames_throws', 'lf_fifty_frames_default_size', 'lf_input_not_mutated']

EXPECTED_EXPRS = ['    public void loadFluidFrames(){', '        fluidFrames = new TextureRegion[2][Liquid.animationFrames];', '        String[] fluidTypes = {"liquid", "gas"};', '                fluidFrames[i][j] = atlas.find("fluid-" + fluidTypes[i] + "-" + j);']

INPUT_SYMBOLS = ['source_renderer_load_fluid_frames_state_input.atlas_regions', 'source_renderer_load_fluid_frames_state_input.error_region', 'source_renderer_load_fluid_frames_state_input.animation_frames', 'source_renderer_load_fluid_frames_state_result.fluid_frames', 'source_renderer_load_fluid_frames_state_result.ops', 'source_renderer_load_fluid_frames_state_result.throws', 'source_renderer_load_fluid_frames_state_result.error']


class RendererLoadFluidFramesTests(unittest.TestCase):
    def test_c08_renderer_load_fluid_frames_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.loadFluidFrames()', ledger['N2815']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2815']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_load_fluid_frames_state', ledger['N2815']['godot_owner'])
        self.assertIn('/root/C08RendererLoadFluidFramesProof', ledger['N2815']['runtime_proof'])
        for name in ['test_c08_renderer_load_fluid_frames_registration', 'test_all_c08_renderer_load_fluid_frames_input_evidence_is_exact', 'test_renderer_load_fluid_frames_state', 'test_reference_graph_and_actual_c08_renderer_load_fluid_frames']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2815']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_load_fluid_frames_state'))
        self.assertTrue(ledger['N2815']['deferred_exprs'])

    def test_all_c08_renderer_load_fluid_frames_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_load_fluid_frames_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2815']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_load_fluid_frames_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_renderer_add_custom_background_state('), state_text.index('static func source_renderer_load_fluid_frames_state('))
        self.assertLess(state_text.index('static func source_renderer_load_fluid_frames_state('), state_text.index('static func source_renderer_get_fluid_frames_state('))
        self.assertIn('static func source_renderer_load_fluid_frames_state(atlas_regions: Dictionary, error_region: Variant, animation_frames: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_load_fluid_frames(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererLoadFluidFramesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_LOAD_FLUID_FRAMES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
