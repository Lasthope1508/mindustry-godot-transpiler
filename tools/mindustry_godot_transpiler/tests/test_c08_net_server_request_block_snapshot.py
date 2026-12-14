import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerRequestBlockSnapshotProof.gd'

PROOF_KEYS = ['null_no_send', 'null_team_not_evaluated', 'other_team_no_send', 'same_team_sent', 'stream_sequence', 'snapshot_to_con', 'final_reset', 'identity']

EXPECTED_EXPRS = ['    public static void requestBlockSnapshot(Player player, int pos){', '        Building build = world.build(pos);', '        if(build != null && build.team == player.team()){', '            netServer.syncStream.reset();', '            netServer.dataStreamWrites.i(build.pos());', '            netServer.dataStreamWrites.s(build.block.id);', '            build.writeSync(netServer.dataStreamWrites);', '            Call.blockSnapshot(player.con, (short)1, netServer.syncStream.toByteArray());']

INPUT_SYMBOLS = ['source_net_server_request_block_snapshot_state_input.player', 'source_net_server_request_block_snapshot_state_input.con', 'source_net_server_request_block_snapshot_state_input.pos', 'source_net_server_request_block_snapshot_state_input.build', 'source_net_server_request_block_snapshot_state_input.build_pos', 'source_net_server_request_block_snapshot_state_input.block_id', 'source_net_server_request_block_snapshot_state_input.build_team', 'source_net_server_request_block_snapshot_state_input.player_team', 'source_net_server_request_block_snapshot_state_result.sent', 'source_net_server_request_block_snapshot_state_result.team_evaluated', 'source_net_server_request_block_snapshot_state_result.ops', 'source_net_server_request_block_snapshot_state_result.player', 'source_net_server_request_block_snapshot_state_result.con', 'source_net_server_request_block_snapshot_state_result.build']


class C08NetServerRequestBlockSnapshotTests(unittest.TestCase):
    def test_c08_net_server_request_block_snapshot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.requestBlockSnapshot(Player, int)', ledger['N2770']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2770']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_request_block_snapshot_state', ledger['N2770']['godot_owner'])
        self.assertIn('/root/C08NetServerRequestBlockSnapshotProof', ledger['N2770']['runtime_proof'])
        for name in ['test_c08_net_server_request_block_snapshot_registration', 'test_all_c08_net_server_request_block_snapshot_input_evidence_is_exact', 'test_net_server_request_block_snapshot_state', 'test_reference_graph_and_actual_c08_net_server_request_block_snapshot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2770']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_request_block_snapshot_state'))
        self.assertTrue(ledger['N2770']['deferred_exprs'])

    def test_all_c08_net_server_request_block_snapshot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_request_block_snapshot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2770']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_request_block_snapshot_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_request_block_snapshot_state(', state)
        self.assertLess(state.index("static func source_net_server_sync_building_state("), state.index("static func source_net_server_request_block_snapshot_state("))
        self.assertLess(state.index("static func source_net_server_request_block_snapshot_state("), state.index("static func source_net_server_client_plan_snapshot_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_request_block_snapshot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerRequestBlockSnapshotProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_REQUEST_BLOCK_SNAPSHOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
