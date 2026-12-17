import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerAdminRequestProof.gd'

PROOF_KEYS = ['admin_request_denied', 'admin_request_invalid_target', 'admin_request_wave', 'admin_request_ban', 'admin_request_ban_no_con_throws', 'admin_request_trace', 'admin_request_switch_team', 'admin_request_kick']

EXPECTED_EXPRS = ['    public static void adminRequest(Player player, Player other, AdminAction action, Object params){', '        if(!player.admin && !player.isLocal()){', '        if(other == null || ((other.admin && !player.isLocal()) && other != player)){', '        switch(action){', '                //no verification is done, so admins can hypothetically spam waves', '                info("&lc@ &fi&lk[&lb@&fi&lk]&fb has skipped the wave.", player.plainName(), player.uuid());', '                netServer.admins.banPlayerIP(other.con.address);', '                other.kick(KickReason.banned);', '                info("&lc@ &fi&lk[&lb@&fi&lk]&fb has banned @ &fi&lk[&lb@&fi&lk]&fb.", player.plainName(), player.uuid(), other.plainName(), other.uuid());', '                info("&lc@ &fi&lk[&lb@&fi&lk]&fb has kicked @ &fi&lk[&lb@&fi&lk]&fb.", player.plainName(), player.uuid(), other.plainName(), other.uuid());', '                TraceInfo info = new TraceInfo(other.con.address, other.uuid(), other.locale, other.con.modclient, other.con.mobile, stats.timesJoined, stats.timesKicked, stats.ips.toArray(String.class), stats.names.toArray(String.class));', '                if(player.con != null){', '                    Call.traceInfo(player.con, other, info);', '                    NetClient.traceInfo(other, info);', '                if(params instanceof Team team){', '                    other.team(team);']

INPUT_SYMBOLS = ['source_net_server_admin_request_state_input.player', 'source_net_server_admin_request_state_input.other', 'source_net_server_admin_request_state_input.action', 'source_net_server_admin_request_state_input.params', 'source_net_server_admin_request_state_input.stats', 'source_net_server_admin_request_state_result.ops', 'source_net_server_admin_request_state_result.outcome', 'source_net_server_admin_request_state_result.is_local_checked', 'source_net_server_admin_request_state_result.throws', 'source_net_server_admin_request_state_result.error']


class C08NetServerAdminRequestTests(unittest.TestCase):
    def test_c08_net_server_admin_request_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.adminRequest(Player,Player,AdminAction,Object)', ledger['N2836']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2836']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_admin_request_state', ledger['N2836']['godot_owner'])
        self.assertIn('/root/C08NetServerAdminRequestProof', ledger['N2836']['runtime_proof'])
        for name in ['test_c08_net_server_admin_request_registration', 'test_all_c08_net_server_admin_request_input_evidence_is_exact', 'test_net_server_admin_request_state', 'test_reference_graph_and_actual_c08_net_server_admin_request']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2836']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_admin_request_state'))
        self.assertTrue(ledger['N2836']['deferred_exprs'])

    def test_all_c08_net_server_admin_request_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_admin_request_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2836']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_admin_request_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_admin_request_state(player: Dictionary, other: Variant, action: String, params: Variant, stats: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_admin_request_state('), state.index('static func source_net_server_request_world_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_admin_request(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerAdminRequestProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_ADMIN_REQUEST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
