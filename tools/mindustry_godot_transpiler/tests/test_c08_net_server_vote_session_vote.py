import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerVoteSessionVoteProof.gd'

PROOF_KEYS = ['vote_first_yes_counts', 'vote_change_of_mind_delta', 'vote_lastip_key_blocks_double', 'vote_bitwise_or_last_vote', 'vote_message_exact', 'vote_message_required_three_at_five', 'vote_delegates_check_pass', 'vote_input_map_not_mutated']

EXPECTED_EXPRS = ['    public class VoteSession{', '        void vote(Player player, int d){', '            int lastVote = voted.get(player.uuid(), 0) | voted.get(admins.getInfo(player.uuid()).lastIP, 0);', '            votes -= lastVote;', '            votes += d;', '            voted.put(player.uuid(), d);', '            voted.put(admins.getInfo(player.uuid()).lastIP, d);', '            Call.sendMessage(Strings.format("[lightgray]@[lightgray] has voted on kicking[orange] @[lightgray].[accent] (@/@)\\n[lightgray]Type[orange] /vote <y/n>[] to agree.",', '            player.name, target.name, votes, votesRequired()));', '            checkPass();']

INPUT_SYMBOLS = ['source_net_server_vote_session_vote_state_input.voted', 'source_net_server_vote_session_vote_state_input.votes', 'source_net_server_vote_session_vote_state_input.player_uuid', 'source_net_server_vote_session_vote_state_input.player_last_ip', 'source_net_server_vote_session_vote_state_input.player_name', 'source_net_server_vote_session_vote_state_input.target_name', 'source_net_server_vote_session_vote_state_input.target_uuid', 'source_net_server_vote_session_vote_state_input.d', 'source_net_server_vote_session_vote_state_input.player_count', 'source_net_server_vote_session_vote_state_input.players', 'source_net_server_vote_session_vote_state_input.kick_duration', 'source_net_server_vote_session_vote_state_result.voted', 'source_net_server_vote_session_vote_state_result.votes', 'source_net_server_vote_session_vote_state_result.message', 'source_net_server_vote_session_vote_state_result.passed', 'source_net_server_vote_session_vote_state_result.ops', 'source_net_server_vote_session_vote_state_result.currently_kicking_cleared', 'source_net_server_vote_session_vote_state_result.task_cancelled']


class C08NetServerVoteSessionVoteTests(unittest.TestCase):
    def test_c08_net_server_vote_session_vote_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.VoteSession.vote(Player, int)', ledger['N2753']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2753']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_vote_session_vote_state', ledger['N2753']['godot_owner'])
        self.assertIn('/root/C08NetServerVoteSessionVoteProof', ledger['N2753']['runtime_proof'])
        for name in ['test_c08_net_server_vote_session_vote_registration', 'test_all_c08_net_server_vote_session_vote_input_evidence_is_exact', 'test_net_server_vote_session_vote_state', 'test_reference_graph_and_actual_c08_net_server_vote_session_vote']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2753']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_vote_session_vote_state'))
        self.assertTrue(ledger['N2753']['deferred_exprs'])

    def test_all_c08_net_server_vote_session_vote_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_vote_session_vote_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2753']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_vote_session_vote_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_client_plan_snapshot_received_state('), state_text.index('static func source_net_server_vote_session_vote_state('))
        self.assertLess(state_text.index('static func source_net_server_vote_session_vote_state('), state_text.index('static func source_net_server_vote_session_check_pass_state('))
        self.assertIn('static func source_net_server_vote_session_vote_state(voted: Dictionary, votes: int, player_uuid: String, player_last_ip: String, player_name: String, target_name: String, target_uuid: String, d: int, player_count: int, players: Array, kick_duration: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_vote_session_vote(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerVoteSessionVoteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_VOTE_SESSION_VOTE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
