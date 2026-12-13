import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameServiceCompleteAchievementProof.gd'

PROOF_KEYS = ['name_identity', 'ops_empty', 'null_name_passthrough', 'empty_name_passthrough', 'distinct_names', 'ops_is_array', 'result_keys', 'no_side_effect_ops']

EXPECTED_EXPRS = ['    public void completeAchievement(String name){', '    }']

INPUT_SYMBOLS = ['source_game_service_complete_achievement_input.name', 'source_game_service_complete_achievement_result.name', 'source_game_service_complete_achievement_result.ops']


class C08GameServiceCompleteAchievementTests(unittest.TestCase):
    def test_c08_game_service_complete_achievement_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GameService.completeAchievement(String)', ledger['N2756']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2756']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_game_service_complete_achievement_state', ledger['N2756']['godot_owner'])
        self.assertIn('/root/C08GameServiceCompleteAchievementProof', ledger['N2756']['runtime_proof'])
        for name in ['test_c08_game_service_complete_achievement_registration', 'test_all_c08_game_service_complete_achievement_input_evidence_is_exact', 'test_game_service_complete_achievement_state', 'test_reference_graph_and_actual_c08_game_service_complete_achievement']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2756']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_complete_achievement_state'))
        self.assertTrue(ledger['N2756']['deferred_exprs'])

    def test_all_c08_game_service_complete_achievement_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_complete_achievement_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/GameService.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2756']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_service_complete_achievement_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_game_service_enabled_state('), state_text.index('static func source_game_service_complete_achievement_state('))
        self.assertLess(state_text.index('static func source_game_service_complete_achievement_state('), state_text.index('static func source_game_service_clear_achievement_state('))
        self.assertIn('static func source_game_service_complete_achievement_state(name: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_service_complete_achievement(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameServiceCompleteAchievementProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_SERVICE_COMPLETE_ACHIEVEMENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
