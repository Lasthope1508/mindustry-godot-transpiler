import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationIsAdminProof.gd'

PROOF_KEYS = [
    'admin_when_admin_and_usid_matches',
    'admin_false_when_not_admin',
    'admin_false_when_usid_mismatch',
    'admin_returns_one_key_envelope',
    'admin_result_has_is_admin_key',
    'admin_deterministic',
    'admin_stateless_across_calls',
    'admin_output_is_bool',
]

EXPECTED_EXPRS = [
    '    public boolean isAdmin(String id, String usid){',
    '        PlayerInfo info = getCreateInfo(id);',
    '        return info.admin && usid.equals(info.adminUsid);',
    'public class Administration{',
]


class C08AdministrationIsAdminTests(unittest.TestCase):
    def test_c08_administration_is_admin_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.isAdmin(String, String) (Administration.java:393-396) is one of
        # the fifteen bundled methods of N2616
        # (batch C8-28 SLOT-A1, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.isAdmin(String, String)',
            ledger['N2616']['java_method'],
        )
        for symbol_name in [
                'source_administration_is_admin_state_input.admin',
                'source_administration_is_admin_state_input.usid_matches',
                'source_administration_is_admin_state_result.is_admin',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2616']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_is_admin_state',
            ledger['N2616']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationIsAdminProof',
            ledger['N2616']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_is_admin_registration',
                'test_all_c08_administration_is_admin_input_evidence_is_exact',
                'test_administration_is_admin_state',
                'test_reference_graph_and_actual_c08_administration_is_admin',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2616']['tests'])
        for symbol_name in [
                'source_administration_is_admin_state_input.admin',
                'source_administration_is_admin_state_input.usid_matches',
                'source_administration_is_admin_state_result.is_admin',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_is_admin_state'))
        self.assertTrue(ledger['N2616']['deferred_exprs'])

    def test_all_c08_administration_is_admin_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_is_admin_state_input.admin',
                'source_administration_is_admin_state_input.usid_matches',
                'source_administration_is_admin_state_result.is_admin',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_is_admin_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2616']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_is_admin_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.isAdmin(String, String) (Administration.java:393-396):
        # the GD function follows the frame of the
        # C8-26 SLOT-A6 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_is_admin_state(admin: bool, usid_matches: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"is_admin": admin and usid_matches}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_is_name_banned_state('), gd_state.index('static func source_administration_is_admin_state('))

        self.assertLess(gd_state.index('static func source_administration_is_admin_state('), gd_state.index('static func source_administration_get_whitelisted_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_is_admin(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationIsAdminProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_IS_ADMIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
