import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATE_FILTER_STATE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MirrorFilterLeftProof.gd'

PROOF_KEYS = [
    'left_true_when_c_left_of_ab',
    'left_false_when_c_right_of_ab',
    'left_false_when_collinear',
    'left_is_bool',
    'left_returns_one_key_envelope',
    'left_result_has_left_key',
    'left_deterministic',
    'left_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    boolean left(Vec2 a, Vec2 b, Vec2 c){',
    '        return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));',
    'public class MirrorFilter extends GenerateFilter{',
]


class C08MirrorFilterLeftTests(unittest.TestCase):
    def test_c08_mirror_filter_left_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MirrorFilter.left(Vec2, Vec2, Vec2) (MirrorFilter.java:92-93) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'MirrorFilter.left(Vec2, Vec2, Vec2)',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_mirror_filter_left_state_input.ax',
            'source_mirror_filter_left_state_input.ay',
            'source_mirror_filter_left_state_input.bx',
            'source_mirror_filter_left_state_input.by',
            'source_mirror_filter_left_state_input.cx',
            'source_mirror_filter_left_state_input.cy',
            'source_mirror_filter_left_state_result.left',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_mirror_filter_left_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MirrorFilterLeftProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_mirror_filter_left_registration',
            'test_all_c08_mirror_filter_left_input_evidence_is_exact',
            'test_mirror_filter_left_state',
            'test_reference_graph_and_actual_c08_mirror_filter_left',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_mirror_filter_left_state_input.ax',
            'source_mirror_filter_left_state_input.ay',
            'source_mirror_filter_left_state_input.bx',
            'source_mirror_filter_left_state_input.by',
            'source_mirror_filter_left_state_input.cx',
            'source_mirror_filter_left_state_input.cy',
            'source_mirror_filter_left_state_result.left',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_left_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_mirror_filter_left_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_mirror_filter_left_state_input.ax',
            'source_mirror_filter_left_state_input.ay',
            'source_mirror_filter_left_state_input.bx',
            'source_mirror_filter_left_state_input.by',
            'source_mirror_filter_left_state_input.cx',
            'source_mirror_filter_left_state_input.cy',
            'source_mirror_filter_left_state_result.left',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_mirror_filter_left_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/MirrorFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mirror_filter_left_state(self):
        gd_state = GENERATE_FILTER_STATE.read_text(encoding='utf-8')
        # MirrorFilter.left(Vec2, Vec2, Vec2) (MirrorFilter.java:92-93):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_mirror_filter_left_state(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> Dictionary:', gd_state)
        self.assertIn('return {"left": (bx - ax) * (cy - ay) > (by - ay) * (cx - ax)}', gd_state)
        self.assertLess(gd_state.index('static func source_spawn_path_filter_is_post_state('), gd_state.index('static func source_mirror_filter_left_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mirror_filter_left(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MirrorFilterLeftProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MIRROR_FILTER_LEFT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
