import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MedianFilterApplyProof.gd'

PROOF_KEYS = ['median_filter_apply_median_picks_middle', 'median_filter_apply_percentile_zero_picks_min', 'median_filter_apply_percentile_one_picks_max', 'median_filter_apply_synthetic_choice_keeps_block', 'median_filter_apply_synthetic_input_keeps_block', 'median_filter_apply_radius_truncates', 'median_filter_apply_overlay_carried_through', 'median_filter_apply_deterministic']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        blocks.clear();', '                if(Mathf.dst2(x, y) > rad*rad) continue;', '                blocks.add(tile.block().id);', '        floors.sort();', '        int floor = floors.get(Math.min((int)(floors.size * percentile), floors.size - 1)), block = blocks.get(Math.min((int)(blocks.size * percentile), blocks.size - 1));', '        if(!content.block(block).synthetic() && !in.block.synthetic()) in.block = content.block(block);', 'public class MedianFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_median_filter_apply_state_input.in_block', 'source_median_filter_apply_state_input.in_block_synthetic', 'source_median_filter_apply_state_input.in_overlay', 'source_median_filter_apply_state_input.radius', 'source_median_filter_apply_state_input.percentile', 'source_median_filter_apply_state_input.in_x', 'source_median_filter_apply_state_input.in_y', 'source_median_filter_apply_state_input.width', 'source_median_filter_apply_state_input.height', 'source_median_filter_apply_state_input.neighborhood', 'source_median_filter_apply_state_input.block_name_by_id', 'source_median_filter_apply_state_input.block_synthetic_by_id']


class C08MedianFilterApplyTests(unittest.TestCase):
    def test_c08_median_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MedianFilter.apply(GenerateInput) (maps/filters/MedianFilter.java)
        # is one of the five bundled methods of N2670 (batch C8-38,
        # C8-31 SLOT-B2, Tier B, canonical-only):
        #     public void apply(GenerateInput in){
        #         int rad = (int)radius;
        #         blocks.clear();
        self.assertIn(
            'MedianFilter.apply(GenerateInput)',
            ledger['N2670']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2670']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_median_filter_apply_state',
            ledger['N2670']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MedianFilterApplyProof',
            ledger['N2670']['runtime_proof'],
        )
        for name in ['test_c08_median_filter_apply_registration', 'test_all_c08_median_filter_apply_input_evidence_is_exact', 'test_median_filter_apply_state', 'test_reference_graph_and_actual_c08_median_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2670']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_median_filter_apply_state'))
        self.assertTrue(ledger['N2670']['deferred_exprs'])

    def test_all_c08_median_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_median_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/MedianFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2670']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_median_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # MedianFilter.apply(GenerateInput) (maps/filters/MedianFilter.java):
        # a neighborhood median over block/floor ids -- the GD
        # function takes the in-block name and its synthetic flag,
        # the radius/percentile, the clamped neighborhood of
        # {block_id, floor_id} triples and the id -> name /
        # id -> synthetic lookups precomputed, and returns the new
        # {block, floor, overlay} triple (overlay carried through
        # untouched). The apply() family appends at the end of the
        # file in draft order (Clear, Blend, Median, OreMedian,
        # Mirror); Median is third, after Blend.
        self.assertLess(state_text.index('static func source_blend_filter_apply_state'), state_text.index('static func source_median_filter_apply_state'))
        self.assertIn('static func source_median_filter_apply_state(in_block: String, in_block_synthetic: bool, in_overlay: String, radius: float, percentile: float, in_x: int, in_y: int, width: int, height: int, neighborhood: Dictionary, block_name_by_id: Dictionary, block_synthetic_by_id: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_median_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MedianFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MEDIAN_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
