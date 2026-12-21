import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DistortFilterApplyProof.gd'

PROOF_KEYS = ['sample_offset', 'floor_overlay_copy', 'block_replace', 'tile_synthetic_guard', 'in_synthetic_guard', 'truncate_clamp', 'negative_truncate', 'ops_order']

EXPECTED_EXPRS = ['        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', '        in.floor = tile.floor();', '        if(!tile.block().synthetic() && !in.block.synthetic()) in.block = tile.block();', '        in.overlay = tile.overlay();']

INPUT_SYMBOLS = ['source_distort_filter_apply_state_input.in_block', 'source_distort_filter_apply_state_input.in_floor', 'source_distort_filter_apply_state_input.in_overlay', 'source_distort_filter_apply_state_input.in_block_synthetic', 'source_distort_filter_apply_state_input.in_x', 'source_distort_filter_apply_state_input.in_y', 'source_distort_filter_apply_state_input.scl', 'source_distort_filter_apply_state_input.mag', 'source_distort_filter_apply_state_input.noise_x', 'source_distort_filter_apply_state_input.noise_y', 'source_distort_filter_apply_state_input.width', 'source_distort_filter_apply_state_input.height', 'source_distort_filter_apply_state_input.grid', 'source_distort_filter_apply_state_result.block', 'source_distort_filter_apply_state_result.floor', 'source_distort_filter_apply_state_result.overlay', 'source_distort_filter_apply_state_result.sample_x', 'source_distort_filter_apply_state_result.sample_y', 'source_distort_filter_apply_state_result.tile_x', 'source_distort_filter_apply_state_result.tile_y', 'source_distort_filter_apply_state_result.block_replaced', 'source_distort_filter_apply_state_result.in_block_synthetic_evaluated', 'source_distort_filter_apply_state_result.ops']


class C08DistortFilterApplyTests(unittest.TestCase):
    def test_c08_distort_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DistortFilter.apply(GenerateInput)', ledger['N2872']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2872']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_distort_filter_apply_state', ledger['N2872']['godot_owner'])
        self.assertIn('/root/C08DistortFilterApplyProof', ledger['N2872']['runtime_proof'])
        for name in ['test_c08_distort_filter_apply_registration', 'test_all_c08_distort_filter_apply_input_evidence_is_exact', 'test_distort_filter_apply_state', 'test_reference_graph_and_actual_c08_distort_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2872']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_distort_filter_apply_state'))
        self.assertTrue(ledger['N2872']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2670' in d for d in ledger['N2872']['deferred_exprs']))

    def test_all_c08_distort_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_distort_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/DistortFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2872']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_distort_filter_apply_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_distort_filter_apply_state(', state)
        self.assertLess(state.index('static func source_mirror_filter_apply_state('), state.index('static func source_distort_filter_apply_state('))
        self.assertLess(state.index('static func source_distort_filter_apply_state('), state.index('static func source_mirror_filter_mirror_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_distort_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DistortFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DISTORT_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
