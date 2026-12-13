import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesEachRunningPredProof.gd'

PROOF_KEYS = ['pred_visited_both_true', 'pred_short_circuit_unqualified', 'pred_visited_order', 'pred_empty', 'pred_none_qualified', 'pred_all_visited', 'pred_count', 'pred_input_not_mutated']
EXPECTED_EXPRS = ['    public <T extends MapObjective> void eachRunning(Boolf<? super MapObjective> pred, Cons<T> cons){', '        all.each(obj -> obj.qualified() && pred.get(obj), cons);']
SYMBOLS = ['source_map_objectives_each_running_pred_state_input.all', 'source_map_objectives_each_running_pred_state_result.visited', 'source_map_objectives_each_running_pred_state_result.visited_count', 'source_map_objectives_each_running_pred_state_result.pred_evaluated']


class C08MapObjectivesEachRunningPredTests(unittest.TestCase):
    def test_c08_map_objectives_each_running_pred_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.eachRunning(Boolf<? super MapObjective>, Cons<T>)', ledger['N2741']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2741']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_each_running_pred_state', ledger['N2741']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesEachRunningPredProof', ledger['N2741']['runtime_proof'])
        for name in ['test_c08_map_objectives_each_running_pred_registration', 'test_all_c08_map_objectives_each_running_pred_input_evidence_is_exact', 'test_map_objectives_each_running_pred_state', 'test_reference_graph_and_actual_c08_map_objectives_each_running_pred']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2741']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_each_running_pred_state'))
        self.assertTrue(ledger['N2741']['deferred_exprs'])

    def test_all_c08_map_objectives_each_running_pred_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_each_running_pred_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2741']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_each_running_pred_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_objectives_each_running_pred_state(', state)
        self.assertLess(state.index('static func source_map_objectives_each_running_state('), state.index('static func source_map_objectives_each_running_pred_state('))
        self.assertLess(state.index('static func source_map_objectives_each_running_pred_state('), state.index('static func source_map_objectives_iterator_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_each_running_pred(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesEachRunningPredProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_EACH_RUNNING_PRED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
