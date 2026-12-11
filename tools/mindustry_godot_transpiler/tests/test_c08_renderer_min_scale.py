import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererMinScaleProof.gd'

PROOF_KEYS = ['cutscene_uses_min_zoom', 'ingame_uses_min_zoom_in_game', 'scl_factor_scales', 'debug_scale_applies', 'min_scale_one_key_envelope', 'min_scale_deterministic', 'min_scale_stateless_across_calls', 'min_scale_is_float']

EXPECTED_EXPRS = ['    public float minScale(){', '        if(control.input.logicCutscene) return Scl.scl(minZoom);', '        return Scl.scl(minZoomInGame);']

INPUT_SYMBOLS = ['source_renderer_min_scale_input.logic_cutscene', 'source_renderer_min_scale_input.min_zoom', 'source_renderer_min_scale_input.min_zoom_in_game', 'source_renderer_min_scale_input.scl', 'source_renderer_min_scale_input.debug_scale', 'source_renderer_min_scale_result.min_scale']


class C08RendererMinScaleTests(unittest.TestCase):
    def test_c08_renderer_min_scale_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.minScale()', ledger['N2671']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2671']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_min_scale_state', ledger['N2671']['godot_owner'])
        self.assertIn('/root/C08RendererMinScaleProof', ledger['N2671']['runtime_proof'])
        for name in ['test_c08_renderer_min_scale_registration', 'test_all_c08_renderer_min_scale_input_evidence_is_exact', 'test_renderer_min_scale_state', 'test_reference_graph_and_actual_c08_renderer_min_scale']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2671']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_min_scale_state'))
        self.assertTrue(ledger['N2671']['deferred_exprs'])

    def test_all_c08_renderer_min_scale_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_min_scale_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2671']['exact_exprs'], expr)

    def test_renderer_min_scale_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_renderer_get_display_scale_state'), state_text.index('static func source_renderer_min_scale_state'))
        self.assertLess(state_text.index('static func source_renderer_min_scale_state'), state_text.index('static func source_renderer_max_scale_state'))
        self.assertIn('static func source_renderer_min_scale_state(logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_min_scale(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererMinScaleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_MIN_SCALE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
