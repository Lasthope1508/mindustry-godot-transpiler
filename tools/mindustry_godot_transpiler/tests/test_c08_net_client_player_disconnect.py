import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientPlayerDisconnectProof.gd'

PROOF_KEYS = ['removed_id_added', 'player_removed', 'player_ids_kept_rest', 'null_state_still_removes_player', 'null_state_no_removed', 'absent_player_noop', 'duplicate_disconnect_set', 'state_identity']

EXPECTED_EXPRS = ['public class NetClient implements ApplicationListener{', '    public static void playerDisconnect(int playerid){', '        if(netClient != null){', '            netClient.addRemovedEntity(playerid);', '        Groups.player.removeByID(playerid);']

INPUT_SYMBOLS = ['source_net_client_player_disconnect_input.state', 'source_net_client_player_disconnect_input.player_ids', 'source_net_client_player_disconnect_input.playerid', 'source_net_client_player_disconnect_result.state', 'source_net_client_player_disconnect_result.removed_ids', 'source_net_client_player_disconnect_result.player_ids', 'source_net_client_player_disconnect_result.player_removed']


class C08NetClientPlayerDisconnectTests(unittest.TestCase):
    def test_c08_net_client_player_disconnect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.playerDisconnect(int)', ledger['N2700']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2700']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_player_disconnect_state', ledger['N2700']['godot_owner'])
        self.assertIn('/root/C08NetClientPlayerDisconnectProof', ledger['N2700']['runtime_proof'])
        for name in ['test_c08_net_client_player_disconnect_registration', 'test_all_c08_net_client_player_disconnect_input_evidence_is_exact', 'test_net_client_player_disconnect_state', 'test_reference_graph_and_actual_c08_net_client_player_disconnect']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2700']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_player_disconnect_state'))
        self.assertTrue(ledger['N2700']['deferred_exprs'])

    def test_all_c08_net_client_player_disconnect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_player_disconnect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2700']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_player_disconnect_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_net_client_player_disconnect_state(state: Variant, player_ids: Array, playerid: int) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_net_client_complete_objective_state('), state_text.index('static func source_net_client_player_disconnect_state('))
        self.assertLess(state_text.index('static func source_net_client_player_disconnect_state('), state_text.index('static func source_net_client_reset_timeout_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_player_disconnect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientPlayerDisconnectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_PLAYER_DISCONNECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
