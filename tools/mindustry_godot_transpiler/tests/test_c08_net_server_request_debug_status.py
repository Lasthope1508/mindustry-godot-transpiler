import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerRequestDebugStatusProof.gd'

PROOF_KEYS = ['flags_all', 'flags_none', 'flags_bits', 'ops_order', 'ops_flags_match', 'player_identity', 'snapshot_fields', 'result_keys']

EXPECTED_EXPRS = ['    @Remote(targets = Loc.client, variants = Variant.one)', '    public static void requestDebugStatus(Player player){', '        int flags =', '        (player.con.hasDisconnected ? 1 : 0) |', '        (player.con.hasConnected ? 2 : 0) |', '        (player.isAdded() ? 4 : 0) |', '        (player.con.hasBegunConnecting ? 8 : 0);', '        Call.debugStatusClient(player.con, flags, player.con.lastReceivedClientSnapshot, player.con.snapshotsSent);', '        Call.debugStatusClientUnreliable(player.con, flags, player.con.lastReceivedClientSnapshot, player.con.snapshotsSent);', '    }']

INPUT_SYMBOLS = ['source_net_server_request_debug_status_input.player', 'source_net_server_request_debug_status_input.has_disconnected', 'source_net_server_request_debug_status_input.has_connected', 'source_net_server_request_debug_status_input.is_added', 'source_net_server_request_debug_status_input.has_begun_connecting', 'source_net_server_request_debug_status_input.last_received_client_snapshot', 'source_net_server_request_debug_status_input.snapshots_sent', 'source_net_server_request_debug_status_result.flags', 'source_net_server_request_debug_status_result.ops']


class C08NetServerRequestDebugStatusTests(unittest.TestCase):
    def test_c08_net_server_request_debug_status_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.requestDebugStatus(Player)', ledger['N2756']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2756']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_request_debug_status_state', ledger['N2756']['godot_owner'])
        self.assertIn('/root/C08NetServerRequestDebugStatusProof', ledger['N2756']['runtime_proof'])
        for name in ['test_c08_net_server_request_debug_status_registration', 'test_all_c08_net_server_request_debug_status_input_evidence_is_exact', 'test_net_server_request_debug_status_state', 'test_reference_graph_and_actual_c08_net_server_request_debug_status']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2756']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_request_debug_status_state'))
        self.assertTrue(ledger['N2756']['deferred_exprs'])

    def test_all_c08_net_server_request_debug_status_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_request_debug_status_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2756']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_request_debug_status_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_add_logic_data_handler_state('), state_text.index('static func source_net_server_request_debug_status_state('))
        self.assertLess(state_text.index('static func source_net_server_request_debug_status_state('), state_text.index('static func source_net_server_debug_status_client_state('))
        self.assertIn('static func source_net_server_request_debug_status_state(player: Variant, has_disconnected: bool, has_connected: bool, is_added: bool, has_begun_connecting: bool, last_received_client_snapshot: int, snapshots_sent: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_request_debug_status(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerRequestDebugStatusProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_REQUEST_DEBUG_STATUS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
