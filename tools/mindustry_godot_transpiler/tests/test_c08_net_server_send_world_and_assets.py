import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerSendWorldAndAssetsProof.gd'

PROOF_KEYS = ['external_branch', 'external_flags', 'external_ops', 'world_branch', 'world_flags_untouched', 'world_ops', 'player_identity', 'branch_exclusive']

EXPECTED_EXPRS = ['    public void sendWorldAndAssets(Player player){', '        if(state.data.hasExternalAssets()){', '            player.con.determiningAssets = true;', '            player.con.receivingAssets = false;', '            player.con.hasConnected = false;', '            sendAssetRequirements(player);', '            sendWorldData(player);']

INPUT_SYMBOLS = ['source_net_server_send_world_and_assets_state_input.player', 'source_net_server_send_world_and_assets_state_input.has_external_assets', 'source_net_server_send_world_and_assets_state_result.branch', 'source_net_server_send_world_and_assets_state_result.determining_assets', 'source_net_server_send_world_and_assets_state_result.receiving_assets', 'source_net_server_send_world_and_assets_state_result.has_connected', 'source_net_server_send_world_and_assets_state_result.ops', 'source_net_server_send_world_and_assets_state_result.player']


class C08NetServerSendWorldAndAssetsTests(unittest.TestCase):
    def test_c08_net_server_send_world_and_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.sendWorldAndAssets(Player)', ledger['N2770']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2770']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_send_world_and_assets_state', ledger['N2770']['godot_owner'])
        self.assertIn('/root/C08NetServerSendWorldAndAssetsProof', ledger['N2770']['runtime_proof'])
        for name in ['test_c08_net_server_send_world_and_assets_registration', 'test_all_c08_net_server_send_world_and_assets_input_evidence_is_exact', 'test_net_server_send_world_and_assets_state', 'test_reference_graph_and_actual_c08_net_server_send_world_and_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2770']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_send_world_and_assets_state'))
        self.assertTrue(ledger['N2770']['deferred_exprs'])

    def test_all_c08_net_server_send_world_and_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_send_world_and_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2770']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_send_world_and_assets_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_send_world_and_assets_state(', state)
        self.assertLess(state.index("static func source_net_client_is_entity_used_state("), state.index("static func source_net_server_send_world_and_assets_state("))
        self.assertLess(state.index("static func source_net_server_send_world_and_assets_state("), state.index("static func source_net_server_votes_required_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_send_world_and_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerSendWorldAndAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_SEND_WORLD_AND_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
