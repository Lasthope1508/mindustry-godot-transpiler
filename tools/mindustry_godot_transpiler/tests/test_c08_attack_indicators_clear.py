import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AttackIndicatorsClearProof.gd'

PROOF_KEYS = ['clear_empties_indicators', 'clear_empties_pos', 'clear_identity_indicators', 'clear_identity_pos', 'clear_empty_noop', 'clear_then_add', 'clear_result_keys', 'clear_many_entries']

EXPECTED_EXPRS = ['public class AttackIndicators{', '    public void clear(){', '        indicators.clear();', '        posToIndex.clear();']

INPUT_SYMBOLS = ['source_attack_indicators_clear_input.indicators', 'source_attack_indicators_clear_input.pos_to_index', 'source_attack_indicators_clear_result.indicators', 'source_attack_indicators_clear_result.pos_to_index']


class C08AttackIndicatorsClearTests(unittest.TestCase):
    def test_c08_attack_indicators_clear_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('AttackIndicators.clear()', ledger['N2693']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2693']['source_symbols'])
        self.assertIn('SourceGameState.source_attack_indicators_clear_state', ledger['N2693']['godot_owner'])
        self.assertIn('/root/C08AttackIndicatorsClearProof', ledger['N2693']['runtime_proof'])
        for name in ['test_c08_attack_indicators_clear_registration', 'test_all_c08_attack_indicators_clear_input_evidence_is_exact', 'test_attack_indicators_clear_state', 'test_reference_graph_and_actual_c08_attack_indicators_clear']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2693']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_attack_indicators_clear_state'))
        self.assertTrue(ledger['N2693']['deferred_exprs'])

    def test_all_c08_attack_indicators_clear_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_attack_indicators_clear_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/AttackIndicators.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2693']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_attack_indicators_clear_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_attack_indicators_list_state('), state_text.index('static func source_attack_indicators_clear_state('))
        self.assertIn('static func source_attack_indicators_clear_state(indicators: Array, pos_to_index: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_attack_indicators_clear(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AttackIndicatorsClearProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ATTACK_INDICATORS_CLEAR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
