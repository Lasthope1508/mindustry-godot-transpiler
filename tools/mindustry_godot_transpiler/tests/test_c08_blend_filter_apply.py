import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BlendFilterApplyProof.gd'

PROOF_KEYS = ['blend_filter_apply_guard_floor_is_block', 'blend_filter_apply_guard_block_is_air', 'blend_filter_apply_found_replaces_floor', 'blend_filter_apply_found_replaces_block', 'blend_filter_apply_not_found_unchanged', 'blend_filter_apply_guard_floor_is_ignore', 'blend_filter_apply_radius_truncates', 'blend_filter_apply_deterministic']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        if(in.floor == block || block == Blocks.air || in.floor == ignore || (!floor.isFloor() && (in.block == block || in.block == ignore))) return;', '        int rad = (int)radius;', '                if(x*x + y*y > rad*rad) continue;', '                if(tile.floor() == block || tile.block() == block || tile.overlay() == block){', 'public class BlendFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_blend_filter_apply_state_input.in_block', 'source_blend_filter_apply_state_input.in_floor', 'source_blend_filter_apply_state_input.in_overlay', 'source_blend_filter_apply_state_input.block', 'source_blend_filter_apply_state_input.floor', 'source_blend_filter_apply_state_input.ignore', 'source_blend_filter_apply_state_input.floor_is_floor', 'source_blend_filter_apply_state_input.radius', 'source_blend_filter_apply_state_input.in_x', 'source_blend_filter_apply_state_input.in_y', 'source_blend_filter_apply_state_input.width', 'source_blend_filter_apply_state_input.height', 'source_blend_filter_apply_state_input.neighborhood']


class C08BlendFilterApplyTests(unittest.TestCase):
    def test_c08_blend_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # BlendFilter.apply(GenerateInput) (maps/filters/BlendFilter.java)
        # is one of the five bundled methods of N2670 (batch C8-38,
        # C8-31 SLOT-B2, Tier B, canonical-only):
        #     public void apply(GenerateInput in){
        #         if(in.floor == block || block == Blocks.air ...
        self.assertIn(
            'BlendFilter.apply(GenerateInput)',
            ledger['N2670']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2670']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_blend_filter_apply_state',
            ledger['N2670']['godot_owner'],
        )
        self.assertIn(
            '/root/C08BlendFilterApplyProof',
            ledger['N2670']['runtime_proof'],
        )
        for name in ['test_c08_blend_filter_apply_registration', 'test_all_c08_blend_filter_apply_input_evidence_is_exact', 'test_blend_filter_apply_state', 'test_reference_graph_and_actual_c08_blend_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2670']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_blend_filter_apply_state'))
        self.assertTrue(ledger['N2670']['deferred_exprs'])

    def test_all_c08_blend_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_blend_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/BlendFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2670']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_blend_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # BlendFilter.apply(GenerateInput) (maps/filters/BlendFilter.java):
        # a neighborhood scan on precomputed tile triples -- the GD
        # function takes the in-triple plus the configured block /
        # floor / ignore names, the floor_is_floor flag, the radius
        # and the clamped neighborhood Dictionary keyed "x,y", and
        # returns the new {block, floor, overlay} triple. The
        # apply() family appends at the end of the file in draft
        # order (Clear, Blend, Median, OreMedian, Mirror); Blend
        # is second, after Clear.
        self.assertLess(state_text.index('static func source_clear_filter_apply_state'), state_text.index('static func source_blend_filter_apply_state'))
        self.assertIn('static func source_blend_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, block: String, floor: String, ignore: String, floor_is_floor: bool, radius: float, in_x: int, in_y: int, width: int, height: int, neighborhood: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_blend_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BlendFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BLEND_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
