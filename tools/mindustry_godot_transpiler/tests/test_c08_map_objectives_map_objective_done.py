import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesMapObjectiveDoneProof.gd'

PROOF_KEYS = ['done_removes_flags', 'done_adds_flags', 'done_remove_before_add', 'done_completed_true', 'done_logic_script_call', 'done_null_code_still_called', 'done_duplicate_added_deduped', 'done_input_not_mutated']
EXPECTED_EXPRS = ['        public void done(){', '            state.rules.objectiveFlags.removeAll(flagsRemoved);', '            state.rules.objectiveFlags.addAll(flagsAdded);', '            completed = true;', '            LExecutor.runLogicScript(completionLogicCode);']
SYMBOLS = ['source_map_objectives_map_objective_done_state_input.flags', 'source_map_objectives_map_objective_done_state_input.flags_removed', 'source_map_objectives_map_objective_done_state_input.flags_added', 'source_map_objectives_map_objective_done_state_input.completion_logic_code', 'source_map_objectives_map_objective_done_state_result.flags', 'source_map_objectives_map_objective_done_state_result.completed', 'source_map_objectives_map_objective_done_state_result.calls']


class C08MapObjectivesMapObjectiveDoneTests(unittest.TestCase):
    def test_c08_map_objectives_map_objective_done_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.MapObjective.done()', ledger['N2741']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2741']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_map_objective_done_state', ledger['N2741']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesMapObjectiveDoneProof', ledger['N2741']['runtime_proof'])
        for name in ['test_c08_map_objectives_map_objective_done_registration', 'test_all_c08_map_objectives_map_objective_done_input_evidence_is_exact', 'test_map_objectives_map_objective_done_state', 'test_reference_graph_and_actual_c08_map_objectives_map_objective_done']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2741']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_done_state'))
        self.assertTrue(ledger['N2741']['deferred_exprs'])

    def test_all_c08_map_objectives_map_objective_done_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_done_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2741']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_map_objective_done_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_objectives_map_objective_done_state(', state)
        self.assertLess(state.index('static func source_map_objectives_each_state('), state.index('static func source_map_objectives_map_objective_done_state('))
        self.assertLess(state.index('static func source_map_objectives_map_objective_done_state('), state.index('static func source_map_objectives_map_objective_dependency_finished_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_map_objective_done(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesMapObjectiveDoneProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_MAP_OBJECTIVE_DONE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
