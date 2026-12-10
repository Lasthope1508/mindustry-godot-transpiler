import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MirrorFilterApplyProof.gd'

PROOF_KEYS = ['mirror_filter_apply_left_side_unchanged', 'mirror_filter_apply_right_side_mirrored', 'mirror_filter_apply_synthetic_block_kept', 'mirror_filter_apply_rotate_mirrors_point', 'mirror_filter_apply_nonsquare_special_case', 'mirror_filter_apply_mirrored_point_clamped', 'mirror_filter_clip_half_line_positive', 'mirror_filter_clip_half_line_negative']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        v1.trnsExact(angle - 90, 1f);', '        if(!left(v1, v2, v3)){', '            Tile tile = in.tile(v3.x, v3.y);', '            if(!tile.block().synthetic()){', '            in.packedData = tile.getPackedData();', '    void mirror(int width, int height, Vec2 p, float x0, float y0, float x1, float y1){', '            p.x = width - p.x - 1;', '    void clipHalfLine(Vec2 v, float xmin, float ymin, float xmax, float ymax){', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'public class MirrorFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_mirror_filter_apply_state_input.in_block', 'source_mirror_filter_apply_state_input.in_floor', 'source_mirror_filter_apply_state_input.in_overlay', 'source_mirror_filter_apply_state_input.in_packed_data', 'source_mirror_filter_apply_state_input.in_x', 'source_mirror_filter_apply_state_input.in_y', 'source_mirror_filter_apply_state_input.width', 'source_mirror_filter_apply_state_input.height', 'source_mirror_filter_apply_state_input.angle', 'source_mirror_filter_apply_state_input.rotate', 'source_mirror_filter_apply_state_input.grid']


class C08MirrorFilterApplyTests(unittest.TestCase):
    def test_c08_mirror_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MirrorFilter.apply(GenerateInput) (maps/filters/MirrorFilter.java)
        # is one of the five bundled methods of N2670 (batch C8-38,
        # C8-31 SLOT-B2, Tier B, canonical-only):
        #     public void apply(GenerateInput in){
        #         v1.trnsExact(angle - 90, 1f);
        self.assertIn(
            'MirrorFilter.apply(GenerateInput)',
            ledger['N2670']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2670']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_mirror_filter_apply_state',
            ledger['N2670']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MirrorFilterApplyProof',
            ledger['N2670']['runtime_proof'],
        )
        for name in ['test_c08_mirror_filter_apply_registration', 'test_all_c08_mirror_filter_apply_input_evidence_is_exact', 'test_mirror_filter_apply_state', 'test_reference_graph_and_actual_c08_mirror_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2670']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_apply_state'))
        self.assertTrue(ledger['N2670']['deferred_exprs'])

    def test_all_c08_mirror_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/MirrorFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2670']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mirror_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # MirrorFilter.apply(GenerateInput) (maps/filters/MirrorFilter.java):
        # mirror math plus a clamped tile lookup -- the GD function
        # takes the in-triple and packed data, the angle/rotate
        # config and the clamped grid Dictionary keyed "x,y" of
        # {block, floor, overlay, packed_data, block_synthetic}
        # triples, and returns the new {block, floor, overlay,
        # packed_data} envelope. The left() test reuses the N2613
        # GD function source_mirror_filter_left_state (call-share,
        # not re-registered); mirror() is inlined and clipHalfLine()
        # rides as the plain _mirror_filter_clip_half_line helper.
        # The apply() family appends at the end of the file in
        # draft order (Clear, Blend, Median, OreMedian, Mirror);
        # Mirror is fifth and last, after OreMedian.
        self.assertLess(state_text.index('static func source_ore_median_filter_apply_state'), state_text.index('static func source_mirror_filter_apply_state'))
        self.assertIn('static func source_mirror_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, in_packed_data: int, in_x: int, in_y: int, width: int, height: int, angle: int, rotate: bool, grid: Dictionary) -> Dictionary:', state_text)
        self.assertIn('static func _mirror_filter_clip_half_line(vx: float, vy: float, xmin: float, ymin: float, xmax: float, ymax: float) -> Vector2:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mirror_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MirrorFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MIRROR_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
