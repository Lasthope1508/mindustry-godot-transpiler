import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidReactProof.gd'

PROOF_KEYS = ['liquid_react_basic_zero', 'liquid_react_negative_amount_zero', 'liquid_react_positive_zero_sign', 'liquid_react_large_amount_zero', 'liquid_react_tile_absent_zero', 'liquid_react_position_ignored', 'liquid_react_empty_other_zero', 'liquid_react_result_is_float']

EXPECTED_EXPRS = ['    public float react(Liquid other, float amount, Tile tile, float x, float y){', '        return 0f;', 'public class Liquid extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_liquid_react_input.other_name', 'source_liquid_react_input.amount', 'source_liquid_react_input.tile_present', 'source_liquid_react_input.x', 'source_liquid_react_input.y', 'source_liquid_react_result.react']


class C08LiquidReactTests(unittest.TestCase):
    def test_c08_liquid_react_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Liquid.react(Liquid, float, Tile, float, float)', ledger['N2685']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2685']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_liquid_react_state', ledger['N2685']['godot_owner'])
        self.assertIn('/root/C08LiquidReactProof', ledger['N2685']['runtime_proof'])
        for name in ['test_c08_liquid_react_registration', 'test_all_c08_liquid_react_input_evidence_is_exact', 'test_liquid_react_state', 'test_reference_graph_and_actual_c08_liquid_react']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2685']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_react_state'))
        self.assertTrue(ledger['N2685']['deferred_exprs'])

    def test_all_c08_liquid_react_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_react_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2685']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_react_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_liquid_bar_color_state('), state_text.index('static func source_liquid_react_state('))
        self.assertLess(state_text.index('static func source_liquid_react_state('), state_text.index('static func source_cell_liquid_react_state('))
        self.assertIn('static func source_liquid_react_state(other_name: String, amount: float, tile_present: bool, x: float, y: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_react(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidReactProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_REACT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
