import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AchievementIsAchievedProof.gd'

PROOF_KEYS = ['is_achieved_cache_true_skips_service', 'is_achieved_service_true_writes_cache', 'is_achieved_service_false_keeps_cache', 'is_achieved_calls_shape', 'is_achieved_name_echoed', 'is_achieved_result_is_bool', 'is_achieved_completed_is_bool', 'is_achieved_deterministic']
EXPECTED_EXPRS = ['public enum Achievement{', '    public boolean isAchieved(){', '        if(completed){', '            return true;', '        return (completed = service.isAchieved(name()));']
SYMBOLS = ['source_achievement_is_achieved_state_input.name', 'source_achievement_is_achieved_state_input.completed', 'source_achievement_is_achieved_state_input.service_achieved', 'source_achievement_is_achieved_state_result.name', 'source_achievement_is_achieved_state_result.achieved', 'source_achievement_is_achieved_state_result.completed', 'source_achievement_is_achieved_state_result.service_consulted', 'source_achievement_is_achieved_state_result.calls']


class C08AchievementIsAchievedTests(unittest.TestCase):
    def test_c08_achievement_is_achieved_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Achievement.isAchieved()', ledger['N2738']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2738']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_achievement_is_achieved_state', ledger['N2738']['godot_owner'])
        self.assertIn('/root/C08AchievementIsAchievedProof', ledger['N2738']['runtime_proof'])
        for name in ['test_c08_achievement_is_achieved_registration', 'test_all_c08_achievement_is_achieved_input_evidence_is_exact', 'test_achievement_is_achieved_state', 'test_reference_graph_and_actual_c08_achievement_is_achieved']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2738']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameServiceState.source_achievement_is_achieved_state'))
        self.assertTrue(ledger['N2738']['deferred_exprs'])

    def test_all_c08_achievement_is_achieved_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_achievement_is_achieved_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/Achievement.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2738']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_achievement_is_achieved_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_achievement_is_achieved_state(', state)
        self.assertIn('"is_achieved"', state)
        self.assertLess(state.index('static func source_achievement_check_completion_state('), state.index('static func source_achievement_is_achieved_state('))
        self.assertLess(state.index('static func source_achievement_is_achieved_state('), state.index('static func source_sstat_max_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_achievement_is_achieved(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AchievementIsAchievedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ACHIEVEMENT_IS_ACHIEVED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
