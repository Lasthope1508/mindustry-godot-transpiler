import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationGetAdminsProof.gd'

PROOF_KEYS = [
    'admins_filters_by_admin_flag',
    'admins_empty_when_none_admin',
    'admins_returns_one_key_envelope',
    'admins_result_has_admins_key',
    'admins_deterministic',
    'admins_stateless_across_calls',
    'admins_output_is_array',
    'admins_envelope_keys_exact',
]

EXPECTED_EXPRS = [
    '    public Seq<PlayerInfo> getAdmins(){',
    '        Seq<PlayerInfo> result = new Seq<>();',
    '            if(info.admin){',
    '        return result;',
    'public class Administration{',
]


class C08AdministrationGetAdminsTests(unittest.TestCase):
    def test_c08_administration_get_admins_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.getAdmins() (Administration.java:294-301) is one of
        # the six bundled methods of N2660
        # (batch C8-36 SLOT-B9, Tier B). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.getAdmins()',
            ledger['N2660']['java_method'],
        )
        for symbol_name in [
                'source_administration_get_admins_state_input.player_infos',
                'source_administration_get_admins_state_result.admins',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2660']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_get_admins_state',
            ledger['N2660']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationGetAdminsProof',
            ledger['N2660']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_get_admins_registration',
                'test_all_c08_administration_get_admins_input_evidence_is_exact',
                'test_administration_get_admins_state',
                'test_reference_graph_and_actual_c08_administration_get_admins',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2660']['tests'])
        for symbol_name in [
                'source_administration_get_admins_state_input.player_infos',
                'source_administration_get_admins_state_result.admins',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_admins_state'))
        self.assertTrue(ledger['N2660']['deferred_exprs'])

    def test_all_c08_administration_get_admins_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_get_admins_state_input.player_infos',
                'source_administration_get_admins_state_result.admins',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_admins_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2660']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_get_admins_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.getAdmins() (Administration.java:294-301):
        # the GD function follows the frame of the
        # C8-30 SLOT-B9 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_get_admins_state(player_infos: Array) -> Dictionary:', gd_state)
        self.assertIn('return {"admins": admins}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_allows_custom_clients_state('), gd_state.index('static func source_administration_get_admins_state('))
        self.assertLess(gd_state.index('static func source_administration_get_admins_state('), gd_state.index('static func source_administration_get_banned_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_get_admins(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationGetAdminsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_GET_ADMINS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
