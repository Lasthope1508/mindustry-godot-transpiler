import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08OreMedianFilterApplyProof.gd'

PROOF_KEYS = ['ore_median_filter_apply_spawn_overlay_unchanged', 'ore_median_filter_apply_median_picks_middle', 'ore_median_filter_apply_percentile_zero_picks_min', 'ore_median_filter_apply_spawn_excluded_from_scan', 'ore_median_filter_apply_two_by_two_mismatch_final_is_median', 'ore_median_filter_apply_radius_truncates', 'ore_median_filter_apply_overlay_name_resolved', 'ore_median_filter_apply_deterministic']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        if(in.overlay == Blocks.spawn) return;', '        int cx = (in.x / 2) * 2;', '                if(tile.overlay() != Blocks.spawn)', '        int index = Math.min((int)(blocks.size * percentile), blocks.size - 1);', '        in.overlay = Vars.content.block(overlay);', 'public class OreMedianFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_ore_median_filter_apply_state_input.in_block', 'source_ore_median_filter_apply_state_input.in_floor', 'source_ore_median_filter_apply_state_input.in_overlay_id', 'source_ore_median_filter_apply_state_input.in_x', 'source_ore_median_filter_apply_state_input.in_y', 'source_ore_median_filter_apply_state_input.width', 'source_ore_median_filter_apply_state_input.height', 'source_ore_median_filter_apply_state_input.radius', 'source_ore_median_filter_apply_state_input.percentile', 'source_ore_median_filter_apply_state_input.air_id', 'source_ore_median_filter_apply_state_input.spawn_id', 'source_ore_median_filter_apply_state_input.neighborhood', 'source_ore_median_filter_apply_state_input.block_name_by_id', 'source_ore_median_filter_apply_state_input.block_static_by_id']


class C08OreMedianFilterApplyTests(unittest.TestCase):
    def test_c08_ore_median_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # OreMedianFilter.apply(GenerateInput)
        # (maps/filters/OreMedianFilter.java) is one of the five
        # bundled methods of N2670 (batch C8-38, C8-31 SLOT-B2,
        # Tier B, canonical-only):
        #     public void apply(GenerateInput in){
        #         if(in.overlay == Blocks.spawn) return;
        self.assertIn(
            'OreMedianFilter.apply(GenerateInput)',
            ledger['N2670']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2670']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_ore_median_filter_apply_state',
            ledger['N2670']['godot_owner'],
        )
        self.assertIn(
            '/root/C08OreMedianFilterApplyProof',
            ledger['N2670']['runtime_proof'],
        )
        for name in ['test_c08_ore_median_filter_apply_registration', 'test_all_c08_ore_median_filter_apply_input_evidence_is_exact', 'test_ore_median_filter_apply_state', 'test_reference_graph_and_actual_c08_ore_median_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2670']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_ore_median_filter_apply_state'))
        self.assertTrue(ledger['N2670']['deferred_exprs'])

    def test_all_c08_ore_median_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_ore_median_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/OreMedianFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2670']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ore_median_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # OreMedianFilter.apply(GenerateInput)
        # (maps/filters/OreMedianFilter.java): a 2x2 overlay check
        # plus a neighborhood median over overlay ids -- the GD
        # function takes the in-block/floor names, the in-overlay
        # id, the radius/percentile, the air/spawn ids and the
        # clamped neighborhood of {overlay_id, block_id} triples
        # with the id -> name / id -> static lookups precomputed,
        # and returns the new {block, floor, overlay} triple. The
        # apply() family appends at the end of the file in draft
        # order (Clear, Blend, Median, OreMedian, Mirror);
        # OreMedian is fourth, after Median.
        self.assertLess(state_text.index('static func source_median_filter_apply_state'), state_text.index('static func source_ore_median_filter_apply_state'))
        self.assertIn('static func source_ore_median_filter_apply_state(in_block: String, in_floor: String, in_overlay_id: int, in_x: int, in_y: int, width: int, height: int, radius: float, percentile: float, air_id: int, spawn_id: int, neighborhood: Dictionary, block_name_by_id: Dictionary, block_static_by_id: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ore_median_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08OreMedianFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ORE_MEDIAN_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
