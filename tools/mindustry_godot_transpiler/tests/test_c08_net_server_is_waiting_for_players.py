import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerIsWaitingForPlayersProof.gd'

PROOF_KEYS = ['waiting_one_team', 'waiting_zero_teams', 'not_waiting_two_teams', 'zero_counts_ignored', 'not_waiting_three_teams', 'non_pvp_false', 'game_over_false', 'waiting_returns_bool_envelope']

EXPECTED_EXPRS = ['    public boolean isWaitingForPlayers(){', '        if(state.rules.pvp && !state.gameOver){', '            int used = 0;', '            for(TeamData t : state.teams.getActive()){', '                if(Groups.player.count(p -> p.team() == t.team) > 0){', '                    used++;', '            return used < 2;', '        return false;', 'public class NetServer implements ApplicationListener{']

INPUT_SYMBOLS = ['source_net_server_is_waiting_for_players_input.pvp', 'source_net_server_is_waiting_for_players_input.game_over', 'source_net_server_is_waiting_for_players_input.active_team_player_counts', 'source_net_server_is_waiting_for_players_result.is_waiting_for_players']


class C08NetServerIsWaitingForPlayersTests(unittest.TestCase):
    def test_c08_net_server_is_waiting_for_players_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.isWaitingForPlayers()', ledger['N2679']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2679']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_is_waiting_for_players_state', ledger['N2679']['godot_owner'])
        self.assertIn('/root/C08NetServerIsWaitingForPlayersProof', ledger['N2679']['runtime_proof'])
        for name in ['test_c08_net_server_is_waiting_for_players_registration', 'test_all_c08_net_server_is_waiting_for_players_input_evidence_is_exact', 'test_net_server_is_waiting_for_players_state', 'test_reference_graph_and_actual_c08_net_server_is_waiting_for_players']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2679']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_is_waiting_for_players_state'))
        self.assertTrue(ledger['N2679']['deferred_exprs'])

    def test_all_c08_net_server_is_waiting_for_players_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_is_waiting_for_players_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2679']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_is_waiting_for_players_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_invalid_state('), state_text.index('static func source_net_server_is_waiting_for_players_state('))
        self.assertLess(state_text.index('static func source_net_server_is_waiting_for_players_state('), state_text.index('static func source_net_server_fix_name_state('))
        self.assertIn('static func source_net_server_is_waiting_for_players_state(pvp: bool, game_over: bool, active_team_player_counts: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_is_waiting_for_players(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerIsWaitingForPlayersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_IS_WAITING_FOR_PLAYERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
