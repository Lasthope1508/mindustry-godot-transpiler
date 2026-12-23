import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SteamAdminFetchCacheBustProof.gd'

PROOF_KEYS = ['not_steam_noop', 'plain_fetch_impl_url0', 'plain_impl_error_propagates', 'cache_bust_http_url', 'sha_replaces_master_all', 'sha_empty_removes_master', 'parse_fail_fallback', 'impl_throw_in_try_fallback']

EXPECTED_EXPRS = ['    public static void fetch(boolean cacheBust){', '        if(!Vars.steam) return;', '        if(cacheBust){ //specific commit avoids the 5 minute cache on the /master/ ref', '            Http.get(Vars.ghApi + "/repos/Anuken/MindustrySteamBans/commits?path=data.json&per_page=1").submit(res -> { //fetch latest commit from api', '                    fetchImpl(Vars.steamBansURLs[0].replace("master", Jval.read(res.getResultAsString()).asArray().first().getString("sha")));', '                    Log.err("Failed to fetch latest commit", e);', '                    fetchImpl(Vars.steamBansURLs[0]);', '            fetchImpl(Vars.steamBansURLs[0]);']

INPUT_SYMBOLS = ['source_steam_admin_fetch_cache_bust_state_input.steam', 'source_steam_admin_fetch_cache_bust_state_input.cache_bust', 'source_steam_admin_fetch_cache_bust_state_input.gh_api', 'source_steam_admin_fetch_cache_bust_state_input.url0', 'source_steam_admin_fetch_cache_bust_state_input.sha', 'source_steam_admin_fetch_cache_bust_state_input.parse_error', 'source_steam_admin_fetch_cache_bust_state_input.impl_error', 'source_steam_admin_fetch_cache_bust_state_result.ops', 'source_steam_admin_fetch_cache_bust_state_result.callback_ops', 'source_steam_admin_fetch_cache_bust_state_result.fetched_url', 'source_steam_admin_fetch_cache_bust_state_result.error']


class C08SteamAdminFetchCacheBustTests(unittest.TestCase):
    def test_c08_steam_admin_fetch_cache_bust_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SteamAdmin.fetch(boolean)', ledger['N2905']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2905']['source_symbols'])
        self.assertIn('SourceNetState.source_steam_admin_fetch_cache_bust_state', ledger['N2905']['godot_owner'])
        self.assertIn('/root/C08SteamAdminFetchCacheBustProof', ledger['N2905']['runtime_proof'])
        for name in ['test_c08_steam_admin_fetch_cache_bust_registration', 'test_all_c08_steam_admin_fetch_cache_bust_input_evidence_is_exact', 'test_steam_admin_fetch_cache_bust_state', 'test_reference_graph_and_actual_c08_steam_admin_fetch_cache_bust']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2905']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_steam_admin_fetch_cache_bust_state'))
        self.assertTrue(ledger['N2905']['deferred_exprs'])
        self.assertTrue(any('fallback' in d for d in ledger['N2905']['deferred_exprs']))

    def test_all_c08_steam_admin_fetch_cache_bust_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_steam_admin_fetch_cache_bust_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/SteamAdmin.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2905']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_steam_admin_fetch_cache_bust_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_steam_admin_fetch_cache_bust_state(', state)
        self.assertLess(state.index('static func source_steam_admin_fetch_state('), state.index('static func source_steam_admin_fetch_cache_bust_state('))
        self.assertLess(state.index('static func source_steam_admin_fetch_cache_bust_state('), state.index('static func source_steam_admin_fetch_impl_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_steam_admin_fetch_cache_bust(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SteamAdminFetchCacheBustProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STEAM_ADMIN_FETCH_CACHE_BUST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
