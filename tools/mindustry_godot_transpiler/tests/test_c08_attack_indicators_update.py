import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AttackIndicatorsUpdateProof.gd'

PROOF_KEYS = ['update_increments_time', 'update_below_duration_kept', 'update_at_duration_removed', 'update_remove_middle_relocates', 'update_remove_last_bug', 'update_all_expire', 'update_float32_rounding', 'update_identity_pos_preserved']

EXPECTED_EXPRS = ['public class AttackIndicators{', '    public void update(){', '        long[] items = indicators.items;', '        for(int i = 0; i < indicators.size; i ++){', '            long l = items[i];', '            items[i] = l = Indicator.time(l, Indicator.time(l) + Time.delta);', '            if(Indicator.time(l) >= duration){', '                //remove the indicator as it has timed out, make sure to not skip the next one', '                indicators.removeIndex(i);', '                posToIndex.remove(Indicator.pos(l));', '                if(indicators.size > 0){', '                    //relocation of head to this new index', '                    posToIndex.put(Indicator.pos(items[i]), i);', '                i --;']

INPUT_SYMBOLS = ['source_attack_indicators_update_input.indicators', 'source_attack_indicators_update_input.pos_to_index', 'source_attack_indicators_update_input.delta', 'source_attack_indicators_update_result.indicators', 'source_attack_indicators_update_result.pos_to_index']


class C08AttackIndicatorsUpdateTests(unittest.TestCase):
    def test_c08_attack_indicators_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('AttackIndicators.update()', ledger['N2693']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2693']['source_symbols'])
        self.assertIn('SourceGameState.source_attack_indicators_update_state', ledger['N2693']['godot_owner'])
        self.assertIn('/root/C08AttackIndicatorsUpdateProof', ledger['N2693']['runtime_proof'])
        for name in ['test_c08_attack_indicators_update_registration', 'test_all_c08_attack_indicators_update_input_evidence_is_exact', 'test_attack_indicators_update_state', 'test_reference_graph_and_actual_c08_attack_indicators_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2693']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_attack_indicators_update_state'))
        self.assertTrue(ledger['N2693']['deferred_exprs'])

    def test_all_c08_attack_indicators_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_attack_indicators_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/AttackIndicators.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2693']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_attack_indicators_update_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_attack_indicators_add_state('), state_text.index('static func source_attack_indicators_update_state('))
        self.assertIn('static func source_attack_indicators_update_state(indicators: Array, pos_to_index: Dictionary, delta: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_attack_indicators_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AttackIndicatorsUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ATTACK_INDICATORS_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
