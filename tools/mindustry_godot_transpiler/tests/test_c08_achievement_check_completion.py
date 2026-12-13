import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AchievementCheckCompletionProof.gd'

PROOF_KEYS = ['check_at_goal_triggers', 'check_below_goal_no_trigger', 'check_no_stat_never_triggers', 'check_achieved_short_circuits_stat', 'check_stat_evaluated_flag', 'check_console_guard_blocks_complete', 'check_triggered_calls_shape', 'check_completed_unchanged']
EXPECTED_EXPRS = ['public enum Achievement{', '    public void checkCompletion(){', '        if(!isAchieved() && stat != null && stat.get() >= statGoal){', '            complete();']
SYMBOLS = ['source_achievement_check_completion_state_input.name', 'source_achievement_check_completion_state_input.completed', 'source_achievement_check_completion_state_input.service_achieved', 'source_achievement_check_completion_state_input.has_stat', 'source_achievement_check_completion_state_input.stat_value', 'source_achievement_check_completion_state_input.stat_goal', 'source_achievement_check_completion_state_input.ui_present', 'source_achievement_check_completion_state_input.consolefrag_present', 'source_achievement_check_completion_state_input.console_shown', 'source_achievement_check_completion_state_input.username', 'source_achievement_check_completion_state_result.name', 'source_achievement_check_completion_state_result.completed', 'source_achievement_check_completion_state_result.achieved', 'source_achievement_check_completion_state_result.stat_evaluated', 'source_achievement_check_completion_state_result.triggered', 'source_achievement_check_completion_state_result.blocked_by_console', 'source_achievement_check_completion_state_result.throws', 'source_achievement_check_completion_state_result.calls']


class C08AchievementCheckCompletionTests(unittest.TestCase):
    def test_c08_achievement_check_completion_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Achievement.checkCompletion()', ledger['N2738']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2738']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_achievement_check_completion_state', ledger['N2738']['godot_owner'])
        self.assertIn('/root/C08AchievementCheckCompletionProof', ledger['N2738']['runtime_proof'])
        for name in ['test_c08_achievement_check_completion_registration', 'test_all_c08_achievement_check_completion_input_evidence_is_exact', 'test_achievement_check_completion_state', 'test_reference_graph_and_actual_c08_achievement_check_completion']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2738']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameServiceState.source_achievement_check_completion_state'))
        self.assertTrue(ledger['N2738']['deferred_exprs'])

    def test_all_c08_achievement_check_completion_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_achievement_check_completion_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/Achievement.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2738']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_achievement_check_completion_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_achievement_check_completion_state(', state)
        self.assertIn('source_achievement_complete_state(', state)
        self.assertLess(state.index('static func source_achievement_uncomplete_state('), state.index('static func source_achievement_check_completion_state('))
        self.assertLess(state.index('static func source_achievement_check_completion_state('), state.index('static func source_achievement_is_achieved_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_achievement_check_completion(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AchievementCheckCompletionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ACHIEVEMENT_CHECK_COMPLETION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
