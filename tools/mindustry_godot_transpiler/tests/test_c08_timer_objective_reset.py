import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TimerObjectiveResetProof.gd'

PROOF_KEYS = ['timer_objective_reset_positive_countup_zeroed', 'timer_objective_reset_negative_countup_zeroed', 'timer_objective_reset_zero_countup_stays_zero', 'timer_objective_reset_large_countup_zeroed', 'timer_objective_reset_result_is_positive_zero', 'timer_objective_reset_negative_zero_input_positive_zero', 'timer_objective_reset_idempotent', 'timer_objective_reset_single_key_envelope']

EXPECTED_EXPRS = ['        public void reset(){', '            countup = 0f;', '    public static class TimerObjective extends MapObjective{']

INPUT_SYMBOLS = ['source_timer_objective_reset_input.countup', 'source_timer_objective_reset_result.countup']


class C08TimerObjectiveResetTests(unittest.TestCase):
    def test_c08_timer_objective_reset_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.TimerObjective.reset()', ledger['N2682']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2682']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_timer_objective_reset_state', ledger['N2682']['godot_owner'])
        self.assertIn('/root/C08TimerObjectiveResetProof', ledger['N2682']['runtime_proof'])
        for name in ['test_c08_timer_objective_reset_registration', 'test_all_c08_timer_objective_reset_input_evidence_is_exact', 'test_timer_objective_reset_state', 'test_reference_graph_and_actual_c08_timer_objective_reset']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2682']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_timer_objective_reset_state'))
        self.assertTrue(ledger['N2682']['deferred_exprs'])

    def test_all_c08_timer_objective_reset_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_timer_objective_reset_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2682']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_timer_objective_reset_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_unit_count_objective_validate_state('), state_text.index('static func source_map_objectives_timer_objective_reset_state('))
        self.assertLess(state_text.index('static func source_map_objectives_timer_objective_reset_state('), state_text.index('static func source_map_objectives_destroy_block_objective_validate_state('))
        self.assertIn('static func source_map_objectives_timer_objective_reset_state(countup: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_timer_objective_reset(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TimerObjectiveResetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TIMER_OBJECTIVE_RESET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
