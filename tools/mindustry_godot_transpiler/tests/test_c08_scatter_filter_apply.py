import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScatterFilterApplyProof.gd'

PROOF_KEYS = ['block_place', 'overlay_place', 'floor_place', 'both_legs', 'chance_equal_passes', 'chance_over_fails', 'flooronto_mismatch', 'short_circuit_ops']

EXPECTED_EXPRS = ['        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', '            if(!block.isOverlay()){', '                in.overlay = block;', '        if(floor != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && chance(in.x, in.y) <= chance){']

INPUT_SYMBOLS = ['source_scatter_filter_apply_state_input.in_block', 'source_scatter_filter_apply_state_input.in_floor', 'source_scatter_filter_apply_state_input.in_overlay', 'source_scatter_filter_apply_state_input.block', 'source_scatter_filter_apply_state_input.floor', 'source_scatter_filter_apply_state_input.flooronto', 'source_scatter_filter_apply_state_input.block_is_overlay', 'source_scatter_filter_apply_state_input.chance_value', 'source_scatter_filter_apply_state_input.chance', 'source_scatter_filter_apply_state_input.in_x', 'source_scatter_filter_apply_state_input.in_y', 'source_scatter_filter_apply_state_result.block', 'source_scatter_filter_apply_state_result.floor', 'source_scatter_filter_apply_state_result.overlay', 'source_scatter_filter_apply_state_result.block_branch', 'source_scatter_filter_apply_state_result.floor_replaced', 'source_scatter_filter_apply_state_result.chance_evaluated_first', 'source_scatter_filter_apply_state_result.chance_evaluated_second', 'source_scatter_filter_apply_state_result.ops']


class C08ScatterFilterApplyTests(unittest.TestCase):
    def test_c08_scatter_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ScatterFilter.apply(GenerateInput)', ledger['N2872']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2872']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_scatter_filter_apply_state', ledger['N2872']['godot_owner'])
        self.assertIn('/root/C08ScatterFilterApplyProof', ledger['N2872']['runtime_proof'])
        for name in ['test_c08_scatter_filter_apply_registration', 'test_all_c08_scatter_filter_apply_input_evidence_is_exact', 'test_scatter_filter_apply_state', 'test_reference_graph_and_actual_c08_scatter_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2872']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_scatter_filter_apply_state'))
        self.assertTrue(ledger['N2872']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2670' in d for d in ledger['N2872']['deferred_exprs']))

    def test_all_c08_scatter_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_scatter_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/ScatterFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2872']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scatter_filter_apply_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_scatter_filter_apply_state(', state)
        self.assertLess(state.index('static func source_mirror_filter_clip_half_line_state('), state.index('static func source_scatter_filter_apply_state('))
        self.assertLess(state.index('static func source_scatter_filter_apply_state('), state.index('static func source_ore_filter_apply_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scatter_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScatterFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCATTER_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
