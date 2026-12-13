import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameServiceTriggerProof.gd'

PROOF_KEYS = ['trigger_registers_event', 'trigger_campaign_completes', 'trigger_non_campaign_no_complete', 'trigger_registration_descriptor', 'trigger_already_achieved_no_calls', 'trigger_console_guard_blocks', 'trigger_throws_on_null_username', 'trigger_echoes_trigger_name']
EXPECTED_EXPRS = ['public class GameService{', '    private void trigger(Trigger trigger, Achievement ach){', '        Events.run(trigger, () -> {', '            if(campaign()){', '                ach.complete();']
SYMBOLS = ['source_game_service_trigger_state_input.trigger', 'source_game_service_trigger_state_input.achievement_name', 'source_game_service_trigger_state_input.completed', 'source_game_service_trigger_state_input.service_achieved', 'source_game_service_trigger_state_input.campaign', 'source_game_service_trigger_state_input.ui_present', 'source_game_service_trigger_state_input.consolefrag_present', 'source_game_service_trigger_state_input.console_shown', 'source_game_service_trigger_state_input.username', 'source_game_service_trigger_state_result.trigger', 'source_game_service_trigger_state_result.achievement', 'source_game_service_trigger_state_result.registered', 'source_game_service_trigger_state_result.campaign', 'source_game_service_trigger_state_result.complete_called', 'source_game_service_trigger_state_result.completed', 'source_game_service_trigger_state_result.blocked_by_console', 'source_game_service_trigger_state_result.throws', 'source_game_service_trigger_state_result.registration', 'source_game_service_trigger_state_result.calls']


class C08GameServiceTriggerTests(unittest.TestCase):
    def test_c08_game_service_trigger_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GameService.trigger(Trigger, Achievement)', ledger['N2739']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2739']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_game_service_trigger_state', ledger['N2739']['godot_owner'])
        self.assertIn('/root/C08GameServiceTriggerProof', ledger['N2739']['runtime_proof'])
        for name in ['test_c08_game_service_trigger_registration', 'test_all_c08_game_service_trigger_input_evidence_is_exact', 'test_game_service_trigger_state', 'test_reference_graph_and_actual_c08_game_service_trigger']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2739']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameServiceState.source_game_service_trigger_state'))
        self.assertTrue(ledger['N2739']['deferred_exprs'])

    def test_all_c08_game_service_trigger_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_trigger_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/GameService.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2739']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_service_trigger_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_game_service_trigger_state(', state)
        self.assertIn('source_achievement_complete_state(', state)
        self.assertLess(state.index('static func source_game_service_save_state('), state.index('static func source_game_service_trigger_state('))
        self.assertLess(state.index('static func source_game_service_trigger_state('), state.index('static func source_game_service_campaign_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_service_trigger(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameServiceTriggerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_SERVICE_TRIGGER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
