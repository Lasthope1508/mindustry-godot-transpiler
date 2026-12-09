import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SteamAdminIsBannedProof.gd'

PROOF_KEYS = ['is_banned_member', 'is_banned_nonmember', 'is_banned_non_steam', 'is_banned_private_lobby', 'is_banned_one_key_envelope', 'is_banned_result_is_bool', 'is_banned_deterministic', 'is_banned_stateless_across_calls']

EXPECTED_EXPRS = ['    public static boolean isBanned(String id){', '        //bans are ignored with private lobbies', '        if(!id.startsWith("steam:") || !Core.settings.getBool("steampublichost2")) return false;', '        return data.bans.contains(id.substring("steam:".length()));', 'public class SteamAdmin{']


class C08SteamAdminIsBannedTests(unittest.TestCase):
    def test_c08_steam_admin_is_banned_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SteamAdmin.isBanned(String) (net/SteamAdmin.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'SteamAdmin.isBanned(String)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_steam_admin_is_banned_state_input.id', 'source_steam_admin_is_banned_state_input.steampublichost2', 'source_steam_admin_is_banned_state_input.bans', 'source_steam_admin_is_banned_state_result.is_banned']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_steam_admin_is_banned_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SteamAdminIsBannedProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_steam_admin_is_banned_registration', 'test_all_c08_steam_admin_is_banned_input_evidence_is_exact', 'test_steam_admin_is_banned_state', 'test_reference_graph_and_actual_c08_steam_admin_is_banned']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_steam_admin_is_banned_state_input.id', 'source_steam_admin_is_banned_state_input.steampublichost2', 'source_steam_admin_is_banned_state_input.bans', 'source_steam_admin_is_banned_state_result.is_banned']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_steam_admin_is_banned_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_steam_admin_is_banned_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_steam_admin_is_banned_state_input.id', 'source_steam_admin_is_banned_state_input.steampublichost2', 'source_steam_admin_is_banned_state_input.bans', 'source_steam_admin_is_banned_state_result.is_banned']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_steam_admin_is_banned_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/SteamAdmin.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_steam_admin_is_banned_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # SteamAdmin.isBanned(String) (net/SteamAdmin.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_steam_admin_is_banned_state(id: String, steampublichost2: bool, bans: Array) -> Dictionary:', state_text)
        self.assertIn('return {"is_banned": bans.has(id.substr(6))}', state_text)
        self.assertLess(state_text.index('static func source_net_server_state'), state_text.index('static func source_steam_admin_is_banned_state'))
        self.assertLess(state_text.index('static func source_steam_admin_is_banned_state'), state_text.index('static func source_steam_admin_is_admin_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_steam_admin_is_banned(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SteamAdminIsBannedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STEAM_ADMIN_IS_BANNED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
