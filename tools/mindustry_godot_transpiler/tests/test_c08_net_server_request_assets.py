import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerRequestAssetsProof.gd'

PROOF_KEYS = ['request_assets_guard_not_begun', 'request_assets_guard_flags', 'request_assets_empty_sends_world', 'request_assets_id_filter', 'request_assets_async_ops', 'request_assets_write_throws', 'request_assets_id_bounds', 'request_assets_single']

EXPECTED_EXPRS = ['    public static void requestAssets(Player player, short[] ids){', '        if(!player.con.hasBegunConnecting || !player.con.determiningAssets || player.con.receivingAssets || player.con.hasConnected) return;', '        player.con.determiningAssets = false;', '        player.con.receivingAssets = true;', '        if(ids.length == 0){  //no assets required, all cached', '            netServer.sendWorldData(player);', '            Seq<DataAsset> res = new Seq<>();', '            Seq<DataAsset> allAssets = state.data.getAllExternalAssets();', '            for(short id : ids){', '                if(id >= allAssets.size || id < 0) continue;', '                res.add(allAssets.get(id));', "            //packing the data and reading it from disk can be async; it shouldn't need to block the main thread.", '                    var stream = new ByteArrayOutputStream();', '                    player.con.sendStreamAsync(new AssetStream(), stream);', '                    Log.err(e);']

INPUT_SYMBOLS = ['source_net_server_request_assets_state_input.player', 'source_net_server_request_assets_state_input.has_begun_connecting', 'source_net_server_request_assets_state_input.determining_assets', 'source_net_server_request_assets_state_input.receiving_assets', 'source_net_server_request_assets_state_input.has_connected', 'source_net_server_request_assets_state_input.ids', 'source_net_server_request_assets_state_input.all_assets', 'source_net_server_request_assets_state_input.formatted_size', 'source_net_server_request_assets_state_input.player_name', 'source_net_server_request_assets_state_input.address', 'source_net_server_request_assets_state_input.uuid', 'source_net_server_request_assets_state_input.write_throws', 'source_net_server_request_assets_state_result.ops', 'source_net_server_request_assets_state_result.requested', 'source_net_server_request_assets_state_result.determining_assets', 'source_net_server_request_assets_state_result.receiving_assets', 'source_net_server_request_assets_state_result.res']


class C08NetServerRequestAssetsTests(unittest.TestCase):
    def test_c08_net_server_request_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.requestAssets(Player,short[])', ledger['N2836']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2836']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_request_assets_state', ledger['N2836']['godot_owner'])
        self.assertIn('/root/C08NetServerRequestAssetsProof', ledger['N2836']['runtime_proof'])
        for name in ['test_c08_net_server_request_assets_registration', 'test_all_c08_net_server_request_assets_input_evidence_is_exact', 'test_net_server_request_assets_state', 'test_reference_graph_and_actual_c08_net_server_request_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2836']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_request_assets_state'))
        self.assertTrue(ledger['N2836']['deferred_exprs'])

    def test_all_c08_net_server_request_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_request_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2836']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_request_assets_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_request_assets_state(player: Variant, has_begun_connecting: bool, determining_assets: bool, receiving_assets: bool, has_connected: bool, ids: Array, all_assets: Array, formatted_size: String, player_name: String, address: String, uuid: String, write_throws: bool) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_request_world_state('), state.index('static func source_net_server_request_assets_state('))
        self.assertLess(state.index('static func source_net_server_request_assets_state('), state.index('static func source_net_server_connect_confirm_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_request_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerRequestAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_REQUEST_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
