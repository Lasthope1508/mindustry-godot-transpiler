import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SteamAdminFetchImplProof.gd'

PROOF_KEYS = ['fetch_first_with_fail_chain', 'timer_scheduled_300_both', 'already_scheduled_no_timer', 'fetch_error_no_schedule', 'fetch_error_keeps_scheduled', 'github_url_verbatim', 'timer_after_fetch_order', 'scheduled_flag_set_true']

EXPECTED_EXPRS = ['    private static final float checkInterval = 60f * 5f;', '    private static void fetchImpl(String githubURL){', '        fetch(githubURL, () -> fetch(Vars.steamBansURLs[1], () -> {}));', '        if(!scheduled){', '            scheduled = true;', '            Timer.schedule(SteamAdmin::fetch, checkInterval, checkInterval);']

INPUT_SYMBOLS = ['source_steam_admin_fetch_impl_state_input.github_url', 'source_steam_admin_fetch_impl_state_input.url1', 'source_steam_admin_fetch_impl_state_input.scheduled', 'source_steam_admin_fetch_impl_state_input.fetch_error', 'source_steam_admin_fetch_impl_state_result.ops', 'source_steam_admin_fetch_impl_state_result.scheduled', 'source_steam_admin_fetch_impl_state_result.error']


class C08SteamAdminFetchImplTests(unittest.TestCase):
    def test_c08_steam_admin_fetch_impl_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SteamAdmin.fetchImpl(String)', ledger['N2905']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2905']['source_symbols'])
        self.assertIn('SourceNetState.source_steam_admin_fetch_impl_state', ledger['N2905']['godot_owner'])
        self.assertIn('/root/C08SteamAdminFetchImplProof', ledger['N2905']['runtime_proof'])
        for name in ['test_c08_steam_admin_fetch_impl_registration', 'test_all_c08_steam_admin_fetch_impl_input_evidence_is_exact', 'test_steam_admin_fetch_impl_state', 'test_reference_graph_and_actual_c08_steam_admin_fetch_impl']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2905']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_steam_admin_fetch_impl_state'))
        self.assertTrue(ledger['N2905']['deferred_exprs'])
        self.assertTrue(any('checkInterval' in d for d in ledger['N2905']['deferred_exprs']))

    def test_all_c08_steam_admin_fetch_impl_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_steam_admin_fetch_impl_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/SteamAdmin.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2905']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_steam_admin_fetch_impl_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_steam_admin_fetch_impl_state(', state)
        self.assertLess(state.index('static func source_steam_admin_fetch_cache_bust_state('), state.index('static func source_steam_admin_fetch_impl_state('))
        self.assertLess(state.index('static func source_steam_admin_fetch_impl_state('), state.index('static func source_steam_admin_fetch_url_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_steam_admin_fetch_impl(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SteamAdminFetchImplProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STEAM_ADMIN_FETCH_IMPL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
