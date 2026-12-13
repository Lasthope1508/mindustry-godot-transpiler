import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientSendMessageSenderProof.gd'

PROOF_KEYS = ['full_ops_order', 'ui_absent_sender_only', 'null_player_no_sender_leg', 'null_unformatted_no_sender_leg', 'both_absent_empty', 'identity_kept', 'fade_time_one', 'message_kept']

EXPECTED_EXPRS = ['    public static void sendMessage(String message, @Nullable String unformatted, @Nullable Player playersender){', '        if(Vars.ui != null){', '            Vars.ui.chatfrag.addMessage(message);', '            Sounds.uiChat.play();', '        if(playersender != null && unformatted != null){', '            playersender.lastText(unformatted);', '            playersender.textFadeTime(1f);', '            Events.fire(new PlayerChatEvent(playersender, unformatted));']

INPUT_SYMBOLS = ['source_net_client_send_message_sender_input.message', 'source_net_client_send_message_sender_input.unformatted', 'source_net_client_send_message_sender_input.player', 'source_net_client_send_message_sender_input.ui_present', 'source_net_client_send_message_sender_result.ops', 'source_net_client_send_message_sender_result.message', 'source_net_client_send_message_sender_result.unformatted', 'source_net_client_send_message_sender_result.player']


class C08NetClientSendMessageSenderTests(unittest.TestCase):
    def test_c08_net_client_send_message_sender_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.sendMessage(String, String, Player)', ledger['N2755']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2755']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_send_message_sender_state', ledger['N2755']['godot_owner'])
        self.assertIn('/root/C08NetClientSendMessageSenderProof', ledger['N2755']['runtime_proof'])
        for name in ['test_c08_net_client_send_message_sender_registration', 'test_all_c08_net_client_send_message_sender_input_evidence_is_exact', 'test_net_client_send_message_sender_state', 'test_reference_graph_and_actual_c08_net_client_send_message_sender']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2755']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_send_message_sender_state'))
        self.assertTrue(ledger['N2755']['deferred_exprs'])

    def test_all_c08_net_client_send_message_sender_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_send_message_sender_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2755']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_send_message_sender_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_effect_reliable_state('), state_text.index('static func source_net_client_send_message_sender_state('))
        self.assertLess(state_text.index('static func source_net_client_send_message_sender_state('), state_text.index('static func source_net_client_send_message_state('))
        self.assertIn('static func source_net_client_send_message_sender_state(message: Variant, unformatted: Variant, player: Variant, ui_present: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_send_message_sender(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientSendMessageSenderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_SEND_MESSAGE_SENDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
