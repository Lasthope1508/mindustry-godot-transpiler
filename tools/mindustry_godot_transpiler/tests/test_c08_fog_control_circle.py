import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlCircleProof.gd'

PROOF_KEYS = ['circle_radius0_single', 'circle_radius1_cross', 'circle_radius2_shape', 'circle_radius3_shape', 'circle_clipped_corner', 'circle_fully_outside', 'circle_negative_radius', 'circle_huge_radius_fills']

EXPECTED_EXPRS = ['    static void circle(Bits arr, int x, int y, int radius){', '        int f = 1 - radius;', '        int ddFx = 1, ddFy = -2 * radius;', '        int px = 0, py = radius;', '        hline(arr, x, x, y + radius);', '        hline(arr, x, x, y - radius);', '        hline(arr, x - radius, x + radius, y);', '        while(px < py){', '            if(f >= 0){', '                py--;', '                ddFy += 2;', '                f += ddFy;', '            px++;', '            ddFx += 2;', '            f += ddFx;', '            hline(arr, x - px, x + px, y + py);', '            hline(arr, x - px, x + px, y - py);', '            hline(arr, x - py, x + py, y + px);', '            hline(arr, x - py, x + py, y - px);', 'public final class FogControl implements CustomChunk{']

INPUT_SYMBOLS = ['source_fog_control_circle_input.bits', 'source_fog_control_circle_input.ww', 'source_fog_control_circle_input.wh', 'source_fog_control_circle_input.x', 'source_fog_control_circle_input.y', 'source_fog_control_circle_input.radius', 'source_fog_control_circle_result.bits']


class C08FogControlCircleTests(unittest.TestCase):
    def test_c08_fog_control_circle_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.circle(Bits, int, int, int)', ledger['N2718']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2718']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_circle_state', ledger['N2718']['godot_owner'])
        self.assertIn('/root/C08FogControlCircleProof', ledger['N2718']['runtime_proof'])
        for name in ['test_c08_fog_control_circle_registration', 'test_all_c08_fog_control_circle_input_evidence_is_exact', 'test_fog_control_circle_state', 'test_reference_graph_and_actual_c08_fog_control_circle']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2718']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_circle_state'))
        self.assertTrue(ledger['N2718']['deferred_exprs'])

    def test_all_c08_fog_control_circle_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_circle_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2718']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_circle_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_fog_control_should_write_state('), state_text.index('static func source_fog_control_circle_state('))
        self.assertIn('static func source_fog_control_circle_state(bits: Array, ww: int, wh: int, x: int, y: int, radius: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_circle(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlCircleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_CIRCLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
