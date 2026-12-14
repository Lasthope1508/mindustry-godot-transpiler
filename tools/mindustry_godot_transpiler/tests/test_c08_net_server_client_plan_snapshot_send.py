import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerClientPlanSnapshotSendProof.gd'

PROOF_KEYS = ['net_server_client_plan_snapshot_send_ops', 'net_server_client_plan_snapshot_send_self_skip', 'net_server_client_plan_snapshot_send_local_skip', 'net_server_client_plan_snapshot_send_con_skip', 'net_server_client_plan_snapshot_send_recipients', 'net_server_client_plan_snapshot_send_keys', 'net_server_client_plan_snapshot_send_repeatable', 'net_server_client_plan_snapshot_send_not_empty']

EXPECTED_EXPRS = ['    static void clientPlanSnapshotSend(Player player, int groupId, ClientBuildPlans plans){', '        for(Player other : player.team().data().players){', '            if(other != player && !other.isLocal() && other.con != null && other.con.isConnected()){', '                Call.clientPlanSnapshotReceived(other.con, player, groupId, plans);']

INPUT_SYMBOLS = ['source_net_server_client_plan_snapshot_send_state_input.player', 'source_net_server_client_plan_snapshot_send_state_input.group_id', 'source_net_server_client_plan_snapshot_send_state_input.plans', 'source_net_server_client_plan_snapshot_send_state_input.others', 'source_net_server_client_plan_snapshot_send_state_result.ops', 'source_net_server_client_plan_snapshot_send_state_result.recipients']


class C08NetServerClientPlanSnapshotSendTests(unittest.TestCase):
    def test_c08_net_server_client_plan_snapshot_send_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.clientPlanSnapshotSend(Player, int, ClientBuildPlans)', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_client_plan_snapshot_send_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08NetServerClientPlanSnapshotSendProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_net_server_client_plan_snapshot_send_registration', 'test_all_c08_net_server_client_plan_snapshot_send_input_evidence_is_exact', 'test_net_server_client_plan_snapshot_send_state', 'test_reference_graph_and_actual_c08_net_server_client_plan_snapshot_send']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_client_plan_snapshot_send_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_net_server_client_plan_snapshot_send_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_client_plan_snapshot_send_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_client_plan_snapshot_send_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_client_plan_snapshot_send_state(player: Dictionary, group_id: int, plans: Variant, others: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_net_server_client_plan_snapshot_received_state("),
            state.index("static func source_net_server_client_plan_snapshot_send_state("),
        )
        self.assertLess(
            state.index("static func source_net_server_client_plan_snapshot_send_state("),
            state.index("static func source_net_server_request_world_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_client_plan_snapshot_send(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerClientPlanSnapshotSendProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_CLIENT_PLAN_SNAPSHOT_SEND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
