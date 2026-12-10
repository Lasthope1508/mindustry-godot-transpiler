import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OBJECTIVES_STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectiveDependencyFinishedProof.gd'

PROOF_KEYS = ['dep_memo_true', 'dep_all_parents_done', 'dep_parent_incomplete', 'dep_no_parents', 'dep_single_parent_done', 'dep_returns_one_key_envelope', 'dep_deterministic', 'dep_stateless_across_calls']

EXPECTED_EXPRS = ['        public final boolean dependencyFinished(){', '            if(depFinished) return true;', '            for(var parent : parents){', '                if(!parent.isCompleted()) return false;', '            return depFinished = true;', '    public static abstract class MapObjective implements Serializable{']


class C08MapObjectiveDependencyFinishedTests(unittest.TestCase):
    def test_c08_map_objective_dependency_finished_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.MapObjective.dependencyFinished()
        # (MapObjectives.java:217-225) is one of the
        # six bundled game/objectives methods of
        # N2658 (batch C8-36 SLOT-B7, Tier B,
        # canonical-only). Pure predicate over
        # precomputed parent completion + memo flag
        # depFinished -- the memo write is NOT
        # modeled. Frame: the frame hands the memo
        # flag plus the per-parent completion flags.
        self.assertIn(
            'MapObjectives.MapObjective.dependencyFinished()',
            ledger['N2658']['java_method'],
        )
        for symbol_name in ['source_map_objectives_map_objective_dependency_finished_state_input.dep_finished', 'source_map_objectives_map_objective_dependency_finished_state_input.parents_completed', 'source_map_objectives_map_objective_dependency_finished_state_result.finished']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2658']['source_symbols'],
                )
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_map_objective_dependency_finished_state',
            ledger['N2658']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapObjectiveDependencyFinishedProof',
            ledger['N2658']['runtime_proof'],
        )
        for name in ['test_c08_map_objective_dependency_finished_registration', 'test_all_c08_map_objective_dependency_finished_input_evidence_is_exact', 'test_map_objective_dependency_finished_state', 'test_reference_graph_and_actual_c08_map_objective_dependency_finished']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2658']['tests'])
        for symbol_name in ['source_map_objectives_map_objective_dependency_finished_state_input.dep_finished', 'source_map_objectives_map_objective_dependency_finished_state_input.parents_completed', 'source_map_objectives_map_objective_dependency_finished_state_result.finished']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_dependency_finished_state'))
        self.assertTrue(ledger['N2658']['deferred_exprs'])

    def test_all_c08_map_objective_dependency_finished_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_objectives_map_objective_dependency_finished_state_input.dep_finished', 'source_map_objectives_map_objective_dependency_finished_state_input.parents_completed', 'source_map_objectives_map_objective_dependency_finished_state_result.finished']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_dependency_finished_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2658']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objective_dependency_finished_state(self):
        objectives_state = OBJECTIVES_STATE.read_text(encoding='utf-8')
        # MapObjectives.MapObjective.dependencyFinished()
        # (MapObjectives.java:217-225): the memo flag
        # short-circuits true; otherwise every parent
        # must be completed. Before isCompleted
        # (Java 228) in Java order.
        for line in ['static func source_map_objectives_map_objective_dependency_finished_state(dep_finished: bool, parents_completed: Array) -> Dictionary:', 'return {"finished": true}', 'return {"finished": not parents_completed.has(false)}']:
            with self.subTest(line=line):
                self.assertIn(line, objectives_state)
        # Placement: dependencyFinished sits after
        # any() and before isCompleted.
        self.assertLess(
            objectives_state.index('static func source_map_objectives_any_state('),
            objectives_state.index('static func source_map_objectives_map_objective_dependency_finished_state('),
        )
        self.assertLess(
            objectives_state.index('static func source_map_objectives_map_objective_dependency_finished_state('),
            objectives_state.index('static func source_map_objectives_map_objective_is_completed_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objective_dependency_finished(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectiveDependencyFinishedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVE_DEPENDENCY_FINISHED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
