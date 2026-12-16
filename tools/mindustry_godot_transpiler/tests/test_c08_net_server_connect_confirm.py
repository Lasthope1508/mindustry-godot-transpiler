import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerConnectConfirmProof.gd'

PROOF_KEYS = ['cc_kicked_returns_before_add', 'cc_null_con_throws_before_add', 'cc_full_connect_ops', 'cc_already_connected_returns_after_confirm', 'cc_motd_off_case_insensitive', 'cc_motd_sent', 'cc_kicked_in_join_no_respawn', 'cc_show_messages_off']

EXPECTED_EXPRS = ['    public static void connectConfirm(Player player){', '        if(player.con.kicked) return;', '        Events.fire(new PlayerConnectionConfirmed(player));', '        Events.fire(new PlayerJoin(player));', '            player.deathTimer = Player.deathDelay;']

INPUT_SYMBOLS = ['source_net_server_connect_confirm_state_input.player', 'source_net_server_connect_confirm_state_input.show_connect_messages', 'source_net_server_connect_confirm_state_input.motd', 'source_net_server_connect_confirm_state_input.death_delay', 'source_net_server_connect_confirm_state_result.ops', 'source_net_server_connect_confirm_state_result.player', 'source_net_server_connect_confirm_state_result.throws', 'source_net_server_connect_confirm_state_result.error']


class NetServerConnectConfirmTests(unittest.TestCase):
    def test_c08_net_server_connect_confirm_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.connectConfirm(Player)', ledger['N2815']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2815']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_connect_confirm_state', ledger['N2815']['godot_owner'])
        self.assertIn('/root/C08NetServerConnectConfirmProof', ledger['N2815']['runtime_proof'])
        for name in ['test_c08_net_server_connect_confirm_registration', 'test_all_c08_net_server_connect_confirm_input_evidence_is_exact', 'test_net_server_connect_confirm_state', 'test_reference_graph_and_actual_c08_net_server_connect_confirm']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2815']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_connect_confirm_state'))
        self.assertTrue(ledger['N2815']['deferred_exprs'])

    def test_all_c08_net_server_connect_confirm_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_connect_confirm_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2815']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_connect_confirm_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_request_world_state('), state_text.index('static func source_net_server_connect_confirm_state('))
        self.assertLess(state_text.index('static func source_net_server_connect_confirm_state('), state_text.index('static func source_net_server_update_state('))
        self.assertIn('static func source_net_server_connect_confirm_state(player: Dictionary, show_connect_messages: bool, motd: String, death_delay: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_connect_confirm(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerConnectConfirmProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_CONNECT_CONFIRM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
