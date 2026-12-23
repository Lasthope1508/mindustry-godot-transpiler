import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SteamAdminFetchUrlProof.gd'

PROOF_KEYS = ['http_chain_order', 'error_leg_log_and_fail', 'error_keeps_old_data', 'submit_posts_and_parses', 'parse_replaces_data', 'kicks_banned_online_in_order', 'parse_fail_keeps_old_and_logs', 'parsed_null_data_null_and_logs']

EXPECTED_EXPRS = ['    private static void fetch(String url, Runnable fail){', '        Http.get(url)', '        .error(t -> {', '            Log.err("Failed to fetch Steam bans", t);', '            fail.run();', '        }).submit(result -> {', '            String text = result.getResultAsString();', '                    data = JsonIO.read(SteamAdminData.class, text);', '                    //kick newly banned people immediately', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', '                    Log.err("Failed to parse Steam ban data", e);']

INPUT_SYMBOLS = ['source_steam_admin_fetch_url_state_input.url', 'source_steam_admin_fetch_url_state_input.fail', 'source_steam_admin_fetch_url_state_input.outcome', 'source_steam_admin_fetch_url_state_input.http_error', 'source_steam_admin_fetch_url_state_input.result_text', 'source_steam_admin_fetch_url_state_input.parse_ok', 'source_steam_admin_fetch_url_state_input.parsed_is_null', 'source_steam_admin_fetch_url_state_input.parsed_bans', 'source_steam_admin_fetch_url_state_input.parsed_admins', 'source_steam_admin_fetch_url_state_input.parse_error', 'source_steam_admin_fetch_url_state_input.players', 'source_steam_admin_fetch_url_state_input.old_bans', 'source_steam_admin_fetch_url_state_input.old_admins', 'source_steam_admin_fetch_url_state_result.ops', 'source_steam_admin_fetch_url_state_result.callback_ops', 'source_steam_admin_fetch_url_state_result.bans', 'source_steam_admin_fetch_url_state_result.admins', 'source_steam_admin_fetch_url_state_result.kicked']


class C08SteamAdminFetchUrlTests(unittest.TestCase):
    def test_c08_steam_admin_fetch_url_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SteamAdmin.fetch(String,Runnable)', ledger['N2905']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2905']['source_symbols'])
        self.assertIn('SourceNetState.source_steam_admin_fetch_url_state', ledger['N2905']['godot_owner'])
        self.assertIn('/root/C08SteamAdminFetchUrlProof', ledger['N2905']['runtime_proof'])
        for name in ['test_c08_steam_admin_fetch_url_registration', 'test_all_c08_steam_admin_fetch_url_input_evidence_is_exact', 'test_steam_admin_fetch_url_state', 'test_reference_graph_and_actual_c08_steam_admin_fetch_url']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2905']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_steam_admin_fetch_url_state'))
        self.assertTrue(ledger['N2905']['deferred_exprs'])
        self.assertTrue(any('parsed_is_null' in d for d in ledger['N2905']['deferred_exprs']))

    def test_all_c08_steam_admin_fetch_url_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_steam_admin_fetch_url_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/SteamAdmin.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2905']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_steam_admin_fetch_url_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_steam_admin_fetch_url_state(', state)
        self.assertLess(state.index('static func source_steam_admin_fetch_impl_state('), state.index('static func source_steam_admin_fetch_url_state('))
        self.assertLess(state.index('static func source_steam_admin_fetch_url_state('), state.index('static func source_steam_admin_is_banned_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_steam_admin_fetch_url(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SteamAdminFetchUrlProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STEAM_ADMIN_FETCH_URL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
