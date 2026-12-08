import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationIsWhitelistedProof.gd'

PROOF_KEYS = [
    'whitelisted_when_disabled',
    'whitelisted_when_contains',
    'whitelisted_false_when_enabled_and_absent',
    'whitelisted_returns_one_key_envelope',
    'whitelisted_result_has_is_whitelisted_key',
    'whitelisted_deterministic',
    'whitelisted_stateless_across_calls',
    'whitelisted_output_is_bool',
]

EXPECTED_EXPRS = [
    '    public boolean isWhitelisted(String id, String usid){',
    '        return !isWhitelistEnabled() || whitelist.contains(usid + id);',
    'public class Administration{',
]


class C08AdministrationIsWhitelistedTests(unittest.TestCase):
    def test_c08_administration_is_whitelisted_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.isWhitelisted(String, String) (Administration.java:359-361) is one of
        # the fifteen bundled methods of N2616
        # (batch C8-28 SLOT-A1, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.isWhitelisted(String, String)',
            ledger['N2616']['java_method'],
        )
        for symbol_name in [
                'source_administration_is_whitelisted_state_input.whitelist_enabled',
                'source_administration_is_whitelisted_state_input.whitelist_contains',
                'source_administration_is_whitelisted_state_result.is_whitelisted',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2616']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_is_whitelisted_state',
            ledger['N2616']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationIsWhitelistedProof',
            ledger['N2616']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_is_whitelisted_registration',
                'test_all_c08_administration_is_whitelisted_input_evidence_is_exact',
                'test_administration_is_whitelisted_state',
                'test_reference_graph_and_actual_c08_administration_is_whitelisted',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2616']['tests'])
        for symbol_name in [
                'source_administration_is_whitelisted_state_input.whitelist_enabled',
                'source_administration_is_whitelisted_state_input.whitelist_contains',
                'source_administration_is_whitelisted_state_result.is_whitelisted',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_is_whitelisted_state'))
        self.assertTrue(ledger['N2616']['deferred_exprs'])

    def test_all_c08_administration_is_whitelisted_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_is_whitelisted_state_input.whitelist_enabled',
                'source_administration_is_whitelisted_state_input.whitelist_contains',
                'source_administration_is_whitelisted_state_result.is_whitelisted',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_is_whitelisted_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2616']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_is_whitelisted_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.isWhitelisted(String, String) (Administration.java:359-361):
        # the GD function follows the frame of the
        # C8-26 SLOT-A6 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_is_whitelisted_state(whitelist_enabled: bool, whitelist_contains: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"is_whitelisted": not whitelist_enabled or whitelist_contains}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_is_whitelist_enabled_state('), gd_state.index('static func source_administration_is_whitelisted_state('))

        self.assertLess(gd_state.index('static func source_administration_is_whitelisted_state('), gd_state.index('static func source_administration_get_whitelisted_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_is_whitelisted(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationIsWhitelistedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_IS_WHITELISTED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
