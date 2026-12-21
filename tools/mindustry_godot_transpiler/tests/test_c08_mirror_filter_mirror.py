import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MirrorFilterMirrorProof.gd'

PROOF_KEYS = ['rotational_rotate', 'rotational_uneven_angle', 'square_reflect', 'vertical_line', 'diagonal_line', 'angle_multiple_90', 'degenerate_nan', 'old_point_both_axes']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_mirror_filter_mirror_state_input.width', 'source_mirror_filter_mirror_state_input.height', 'source_mirror_filter_mirror_state_input.px', 'source_mirror_filter_mirror_state_input.py', 'source_mirror_filter_mirror_state_input.angle', 'source_mirror_filter_mirror_state_input.rotate', 'source_mirror_filter_mirror_state_input.x0', 'source_mirror_filter_mirror_state_input.y0', 'source_mirror_filter_mirror_state_input.x1', 'source_mirror_filter_mirror_state_input.y1', 'source_mirror_filter_mirror_state_result.p', 'source_mirror_filter_mirror_state_result.rotational', 'source_mirror_filter_mirror_state_result.a', 'source_mirror_filter_mirror_state_result.b', 'source_mirror_filter_mirror_state_result.angle_evaluated']


class C08MirrorFilterMirrorTests(unittest.TestCase):
    def test_c08_mirror_filter_mirror_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MirrorFilter.mirror(int,int,Vec2,float,float,float,float)', ledger['N2872']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2872']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_mirror_filter_mirror_state', ledger['N2872']['godot_owner'])
        self.assertIn('/root/C08MirrorFilterMirrorProof', ledger['N2872']['runtime_proof'])
        for name in ['test_c08_mirror_filter_mirror_registration', 'test_all_c08_mirror_filter_mirror_input_evidence_is_exact', 'test_mirror_filter_mirror_state', 'test_reference_graph_and_actual_c08_mirror_filter_mirror']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2872']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_mirror_state'))
        self.assertTrue(ledger['N2872']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2670' in d for d in ledger['N2872']['deferred_exprs']))

    def test_all_c08_mirror_filter_mirror_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_mirror_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/MirrorFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2872']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mirror_filter_mirror_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mirror_filter_mirror_state(', state)
        self.assertLess(state.index('static func source_distort_filter_apply_state('), state.index('static func source_mirror_filter_mirror_state('))
        self.assertLess(state.index('static func source_mirror_filter_mirror_state('), state.index('static func source_mirror_filter_clip_half_line_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mirror_filter_mirror(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MirrorFilterMirrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MIRROR_FILTER_MIRROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
