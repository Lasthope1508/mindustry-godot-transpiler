import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TimerObjectiveUpdateProof.gd'

PROOF_KEYS = ['accumulates_delta', 'threshold_product', 'inclusive_boundary_done', 'below_threshold_not_done', 'multiplier_scales_threshold', 'zero_delta_unchanged', 'float32_countup', 'done_bool_type']

EXPECTED_EXPRS = ['        public boolean update(){', '            return (countup += Time.delta) >= duration * state.rules.objectiveTimerMultiplier;']

INPUT_SYMBOLS = ['source_timer_objective_update_state_input.countup', 'source_timer_objective_update_state_input.delta', 'source_timer_objective_update_state_input.duration', 'source_timer_objective_update_state_input.multiplier', 'source_timer_objective_update_state_result.countup', 'source_timer_objective_update_state_result.threshold', 'source_timer_objective_update_state_result.done']


class C08TimerObjectiveUpdateTests(unittest.TestCase):
    def test_c08_timer_objective_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TimerObjective.update()', ledger['N2794']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2794']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_timer_objective_update_state', ledger['N2794']['godot_owner'])
        self.assertIn('/root/C08TimerObjectiveUpdateProof', ledger['N2794']['runtime_proof'])
        for name in ['test_c08_timer_objective_update_registration', 'test_all_c08_timer_objective_update_input_evidence_is_exact', 'test_timer_objective_update_state', 'test_reference_graph_and_actual_c08_timer_objective_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2794']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_timer_objective_update_state'))
        self.assertTrue(ledger['N2794']['deferred_exprs'])

    def test_all_c08_timer_objective_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_timer_objective_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2794']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_timer_objective_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_timer_objective_update_state(', state)
        self.assertLess(state.index('static func source_map_objectives_unit_count_objective_validate_state('), state.index('static func source_timer_objective_update_state('))
        self.assertLess(state.index('static func source_timer_objective_update_state('), state.index('static func source_map_objectives_timer_objective_reset_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_timer_objective_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TimerObjectiveUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TIMER_OBJECTIVE_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
