import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererGetFluidFramesProof.gd'

PROOF_KEYS = ['renderer_get_fluid_frames_null_reloads', 'renderer_get_fluid_frames_disposed_reloads', 'renderer_get_fluid_frames_present_keeps_identity', 'renderer_get_fluid_frames_null_short_circuit', 'renderer_get_fluid_frames_healthy_no_ops', 'renderer_get_fluid_frames_loaded_identity', 'renderer_get_fluid_frames_guard_two_when_present', 'renderer_get_fluid_frames_reload_op_shape']

EXPECTED_EXPRS = ['    public TextureRegion[][] getFluidFrames(){', '        if(fluidFrames == null || fluidFrames[0][0].texture.isDisposed()){', '            loadFluidFrames();', '        return fluidFrames;']

INPUT_SYMBOLS = ['source_renderer_get_fluid_frames_state_input.fluid_frames_present', 'source_renderer_get_fluid_frames_state_input.first_texture_disposed', 'source_renderer_get_fluid_frames_state_input.fluid_frames', 'source_renderer_get_fluid_frames_state_input.loaded_fluid_frames', 'source_renderer_get_fluid_frames_state_result.fluid_frames', 'source_renderer_get_fluid_frames_state_result.ops', 'source_renderer_get_fluid_frames_state_result.reloaded', 'source_renderer_get_fluid_frames_state_result.guard_evaluated']


class C08RendererGetFluidFramesTests(unittest.TestCase):
    def test_c08_renderer_get_fluid_frames_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.getFluidFrames()', ledger['N2765']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2765']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_get_fluid_frames_state', ledger['N2765']['godot_owner'])
        self.assertIn('/root/C08RendererGetFluidFramesProof', ledger['N2765']['runtime_proof'])
        for name in ['test_c08_renderer_get_fluid_frames_registration', 'test_all_c08_renderer_get_fluid_frames_input_evidence_is_exact', 'test_renderer_get_fluid_frames_state', 'test_reference_graph_and_actual_c08_renderer_get_fluid_frames']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2765']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_get_fluid_frames_state'))
        self.assertTrue(ledger['N2765']['deferred_exprs'])

    def test_all_c08_renderer_get_fluid_frames_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_get_fluid_frames_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2765']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_get_fluid_frames_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_get_fluid_frames_state(fluid_frames_present: bool, first_texture_disposed: bool, fluid_frames: Variant, loaded_fluid_frames: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_renderer_add_custom_background_state("),
            state.index("static func source_renderer_get_fluid_frames_state("),
        )
        self.assertLess(
            state.index("static func source_renderer_get_fluid_frames_state("),
            state.index("static func source_renderer_update_all_darkness_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_get_fluid_frames(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererGetFluidFramesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_GET_FLUID_FRAMES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
