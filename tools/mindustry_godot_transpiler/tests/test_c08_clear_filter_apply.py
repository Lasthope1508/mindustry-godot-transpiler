import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ClearFilterApplyProof.gd'

PROOF_KEYS = ['clear_filter_apply_ignore_guard_blocks', 'clear_filter_apply_replace_air_overlay', 'clear_filter_apply_replace_air_block', 'clear_filter_apply_replace_overlay', 'clear_filter_apply_replace_floor', 'clear_filter_apply_replace_block', 'clear_filter_apply_no_match_unchanged', 'clear_filter_apply_overlay_target_match']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        if(ignore != Blocks.air && (in.block == ignore || in.floor == ignore || in.overlay == ignore)) return;', '        if(in.block == target || in.floor == target || (target.isOverlay() && in.overlay == target)){', '            //special case: when air is the result, replace only the overlay or wall', '            if(replace == Blocks.air){', 'public class ClearFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_clear_filter_apply_state_input.in_block', 'source_clear_filter_apply_state_input.in_floor', 'source_clear_filter_apply_state_input.in_overlay', 'source_clear_filter_apply_state_input.target', 'source_clear_filter_apply_state_input.replace', 'source_clear_filter_apply_state_input.ignore', 'source_clear_filter_apply_state_input.target_is_overlay', 'source_clear_filter_apply_state_input.replace_is_overlay', 'source_clear_filter_apply_state_input.replace_is_floor']


class C08ClearFilterApplyTests(unittest.TestCase):
    def test_c08_clear_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ClearFilter.apply(GenerateInput) (maps/filters/ClearFilter.java)
        # is one of the five bundled methods of N2670 (batch C8-38,
        # C8-31 SLOT-B2, Tier B, canonical-only):
        #     public void apply(GenerateInput in){
        #         if(ignore != Blocks.air && ...
        self.assertIn(
            'ClearFilter.apply(GenerateInput)',
            ledger['N2670']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2670']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_clear_filter_apply_state',
            ledger['N2670']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ClearFilterApplyProof',
            ledger['N2670']['runtime_proof'],
        )
        for name in ['test_c08_clear_filter_apply_registration', 'test_all_c08_clear_filter_apply_input_evidence_is_exact', 'test_clear_filter_apply_state', 'test_reference_graph_and_actual_c08_clear_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2670']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_clear_filter_apply_state'))
        self.assertTrue(ledger['N2670']['deferred_exprs'])

    def test_all_c08_clear_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_clear_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/ClearFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2670']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_clear_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # ClearFilter.apply(GenerateInput) (maps/filters/ClearFilter.java):
        # a pure per-tile transform on precomputed names -- the GD
        # function takes the in-triple plus target/replace/ignore
        # names and the isOverlay/isFloor flags precomputed, and
        # returns the new {block, floor, overlay} triple. The
        # apply() family appends at the end of the file in draft
        # order (Clear, Blend, Median, OreMedian, Mirror); Clear
        # is first, after the last icon() function.
        self.assertLess(state_text.index('static func source_terrain_filter_icon_state'), state_text.index('static func source_clear_filter_apply_state'))
        self.assertIn('static func source_clear_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, target: String, replace: String, ignore: String, target_is_overlay: bool, replace_is_overlay: bool, replace_is_floor: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_clear_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ClearFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CLEAR_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
