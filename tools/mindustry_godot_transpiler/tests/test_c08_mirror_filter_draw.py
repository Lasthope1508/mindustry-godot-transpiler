import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MirrorFilterDrawProof.gd'

PROOF_KEYS = ['center_line_endpoints_and_ops', 'image_null_super_draw_no_throw_then_get_width', 'drawable_null_after_size', 'scaling_fit_wide_source', 'zero_min_size_nan_vsize', 'angle_45_diagonal_clip', 'stroke_throw_skips_line_reset', 'line_throw_skips_reset']

EXPECTED_EXPRS = ['    public void draw(Image image){', '        super.draw(image);', '        float imageGetWidth = image.getWidth()/2f;', '        float imageGetHeight = image.getHeight()/2f;', '        float size = Math.max(imageGetWidth, imageGetHeight);', '        Vec2 vsize = Scaling.fit.apply(image.getDrawable().getMinWidth(), image.getDrawable().getMinHeight(), imageGetWidth, imageGetHeight);', '        Tmp.v1.trns(angle - 90, size);', '        clipHalfLine(Tmp.v1, -vsize.x, -vsize.y, vsize.x, vsize.y);', '        Tmp.v2.set(Tmp.v1).scl(-1f); //opposite of v1', '        Tmp.v1.add(imageGetWidth + image.x, imageGetHeight + image.y);', '        Tmp.v2.add(imageGetWidth + image.x, imageGetHeight + image.y);', '        Lines.stroke(Scl.scl(3f), Pal.accent);', '        Lines.line(Tmp.v1.x, Tmp.v1.y, Tmp.v2.x, Tmp.v2.y);', '        Draw.reset();']

INPUT_SYMBOLS = ['source_mirror_filter_draw_state_input.image_null', 'source_mirror_filter_draw_state_input.image_width', 'source_mirror_filter_draw_state_input.image_height', 'source_mirror_filter_draw_state_input.drawable_null', 'source_mirror_filter_draw_state_input.drawable_min_width', 'source_mirror_filter_draw_state_input.drawable_min_height', 'source_mirror_filter_draw_state_input.angle', 'source_mirror_filter_draw_state_input.image_x', 'source_mirror_filter_draw_state_input.image_y', 'source_mirror_filter_draw_state_input.scl_thickness', 'source_mirror_filter_draw_state_input.tmp_v1_before_x', 'source_mirror_filter_draw_state_input.tmp_v1_before_y', 'source_mirror_filter_draw_state_input.tmp_v2_before_x', 'source_mirror_filter_draw_state_input.tmp_v2_before_y', 'source_mirror_filter_draw_state_input.stroke_throws', 'source_mirror_filter_draw_state_input.line_throws', 'source_mirror_filter_draw_state_result.image_get_width', 'source_mirror_filter_draw_state_result.image_get_height', 'source_mirror_filter_draw_state_result.size', 'source_mirror_filter_draw_state_result.vsize', 'source_mirror_filter_draw_state_result.tmp_v1', 'source_mirror_filter_draw_state_result.tmp_v2', 'source_mirror_filter_draw_state_result.ops', 'source_mirror_filter_draw_state_result.reset_called', 'source_mirror_filter_draw_state_result.thrown_error', 'source_mirror_filter_draw_state_result.thrown_stage']


class C08MirrorFilterDrawTests(unittest.TestCase):
    def test_c08_mirror_filter_draw_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MirrorFilter.draw(Image)', ledger['N2923']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2923']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_mirror_filter_draw_state', ledger['N2923']['godot_owner'])
        self.assertIn('/root/C08MirrorFilterDrawProof', ledger['N2923']['runtime_proof'])
        for name in ['test_c08_mirror_filter_draw_registration', 'test_all_c08_mirror_filter_draw_input_evidence_is_exact', 'test_mirror_filter_draw_state', 'test_reference_graph_and_actual_c08_mirror_filter_draw']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2923']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_draw_state'))
        self.assertTrue(ledger['N2923']['deferred_exprs'])
        self.assertTrue(any('presentation-descriptor' in d.lower() for d in ledger['N2923']['deferred_exprs']))

    def test_all_c08_mirror_filter_draw_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_draw_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/MirrorFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2923']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mirror_filter_draw_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mirror_filter_draw_state(', state)
        self.assertLess(state.index('static func source_mirror_filter_apply_state('), state.index('static func source_mirror_filter_draw_state('))
        self.assertLess(state.index('static func source_mirror_filter_draw_state('), state.index('static func source_mirror_filter_mirror_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mirror_filter_draw(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MirrorFilterDrawProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MIRROR_FILTER_DRAW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
