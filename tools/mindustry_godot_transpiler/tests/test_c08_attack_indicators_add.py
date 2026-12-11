import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AttackIndicatorsAddProof.gd'

PROOF_KEYS = ['add_new_packed', 'add_existing_resets_time', 'add_second_pos', 'add_negative_coords', 'add_short_wrap', 'add_identity', 'add_stale_index_noop', 'add_preserves_others']

EXPECTED_EXPRS = ['public class AttackIndicators{', '    public void add(int x, int y){', '        int pos = Point2.pack(x, y);', '        int index = posToIndex.get(pos, -1);', '        //there is an existing indicator...', '        if(index != -1){', '            //reset its time (new attack)', '            indicators.items[index] = Indicator.time(indicators.items[index], 0f);', '        }else{', '            //new indicator created', '            indicators.add(Indicator.get(pos, 0f));', '            posToIndex.put(pos, indicators.size - 1);']

INPUT_SYMBOLS = ['source_attack_indicators_add_input.x', 'source_attack_indicators_add_input.y', 'source_attack_indicators_add_input.indicators', 'source_attack_indicators_add_input.pos_to_index', 'source_attack_indicators_add_result.indicators', 'source_attack_indicators_add_result.pos_to_index']


class C08AttackIndicatorsAddTests(unittest.TestCase):
    def test_c08_attack_indicators_add_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('AttackIndicators.add(int, int)', ledger['N2693']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2693']['source_symbols'])
        self.assertIn('SourceGameState.source_attack_indicators_add_state', ledger['N2693']['godot_owner'])
        self.assertIn('/root/C08AttackIndicatorsAddProof', ledger['N2693']['runtime_proof'])
        for name in ['test_c08_attack_indicators_add_registration', 'test_all_c08_attack_indicators_add_input_evidence_is_exact', 'test_attack_indicators_add_state', 'test_reference_graph_and_actual_c08_attack_indicators_add']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2693']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_attack_indicators_add_state'))
        self.assertTrue(ledger['N2693']['deferred_exprs'])

    def test_all_c08_attack_indicators_add_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_attack_indicators_add_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/AttackIndicators.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2693']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_attack_indicators_add_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_attack_indicators_clear_state('), state_text.index('static func source_attack_indicators_add_state('))
        self.assertIn('static func source_attack_indicators_add_state(x: int, y: int, indicators: Array, pos_to_index: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_attack_indicators_add(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AttackIndicatorsAddProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ATTACK_INDICATORS_ADD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
