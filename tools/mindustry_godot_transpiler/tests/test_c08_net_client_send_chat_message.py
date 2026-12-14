import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientSendChatMessageProof.gd'

PROOF_KEYS = ['net_client_send_chat_message_ops', 'net_client_send_chat_message_spam_kick', 'net_client_send_chat_message_young_return', 'net_client_send_chat_message_null_and_limit', 'net_client_send_chat_message_filtered_suppress', 'net_client_send_chat_message_command_invalid', 'net_client_send_chat_message_keys', 'net_client_send_chat_message_repeatable']

EXPECTED_EXPRS = ['    public static void sendChatMessage(Player player, String message){', '        if(net.server() && player != null && player.con != null && (Time.timeSinceMillis(player.con.connectTime) < 500 || !player.con.hasConnected || !player.isAdded())) return;', '        if(player != null && player.con != null && !player.con.chatRate.allow(2000, Config.chatSpamLimit.num())){', '            player.con.kick(KickReason.kick);', '            netServer.admins.blacklistDos(player.con.address);', '        if(message == null) return;', '        if(message.length() > maxTextLength){', '            throw new ValidateException(player, "Player has sent a message above the text limit.");', '        message = message.replace("\\n", "");', '        Events.fire(new PlayerChatEvent(player, message));', '        if(message.startsWith(netServer.clientCommands.getPrefix()) && Config.logCommands.bool()){', '            Log.info("<&fi@: @&fr>", "&lk" + player.plainName(), "&lw" + message);', '        CommandResponse response = netServer.clientCommands.handleMessage(message, player);', '        if(response.type == ResponseType.noCommand){ //no command to handle', '            message = netServer.admins.filterMessage(player, message);', '            if(!headless){', '                sendMessage(netServer.chatFormatter.format(player, message), message, player);', '            Log.info("&fi@: @", "&lc" + player.plainName(), "&lw" + message);', '            Call.sendMessage(netServer.chatFormatter.format(player, message), message, player);', '            if(response.type != ResponseType.valid){', '                String text = netServer.invalidHandler.handle(player, response);', '                    player.sendMessage(text);']

INPUT_SYMBOLS = ['source_net_client_send_chat_message_state_input.player', 'source_net_client_send_chat_message_state_input.message', 'source_net_client_send_chat_message_state_input.net_server', 'source_net_client_send_chat_message_state_input.max_text_length', 'source_net_client_send_chat_message_state_input.command_prefix', 'source_net_client_send_chat_message_state_input.log_commands', 'source_net_client_send_chat_message_state_input.response_type', 'source_net_client_send_chat_message_state_input.filtered_message', 'source_net_client_send_chat_message_state_input.headless', 'source_net_client_send_chat_message_state_input.formatted_message', 'source_net_client_send_chat_message_state_input.invalid_text', 'source_net_client_send_chat_message_state_result.ops', 'source_net_client_send_chat_message_state_result.message', 'source_net_client_send_chat_message_state_result.throws', 'source_net_client_send_chat_message_state_result.error']


class C08NetClientSendChatMessageTests(unittest.TestCase):
    def test_c08_net_client_send_chat_message_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.sendChatMessage(Player, String)', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_send_chat_message_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08NetClientSendChatMessageProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_net_client_send_chat_message_registration', 'test_all_c08_net_client_send_chat_message_input_evidence_is_exact', 'test_net_client_send_chat_message_state', 'test_reference_graph_and_actual_c08_net_client_send_chat_message']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_client_send_chat_message_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_net_client_send_chat_message_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_send_chat_message_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_send_chat_message_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_client_send_chat_message_state(player: Dictionary, message: Variant, net_server: bool, max_text_length: int, command_prefix: String, log_commands: bool, response_type: String, filtered_message: Variant, headless: bool, formatted_message: String, invalid_text: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_net_client_send_message_state("),
            state.index("static func source_net_client_send_chat_message_state("),
        )
        self.assertLess(
            state.index("static func source_net_client_send_chat_message_state("),
            state.index("static func source_net_client_connect_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_send_chat_message(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientSendChatMessageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_SEND_CHAT_MESSAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
