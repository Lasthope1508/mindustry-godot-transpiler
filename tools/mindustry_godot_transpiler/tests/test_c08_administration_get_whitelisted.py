import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationGetWhitelistedProof.gd'

PROOF_KEYS = [
    'get_whitelisted_selects_only_whitelisted',
    'get_whitelisted_empty_when_none_whitelisted',
    'get_whitelisted_all_when_all_whitelisted',
    'get_whitelisted_preserves_order',
    'get_whitelisted_returns_one_key_envelope',
    'get_whitelisted_result_has_whitelisted_key',
    'get_whitelisted_deterministic',
    'get_whitelisted_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public Seq<PlayerInfo> getWhitelisted(){',
    '        return playerInfo.values().toSeq().select(p -> isWhitelisted(p.id, p.adminUsid));',
    'public class Administration{',
]


class C08AdministrationGetWhitelistedTests(unittest.TestCase):
    def test_c08_administration_get_whitelisted_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.getWhitelisted() (Administration.java:455-456) is one of
        # the eight bundled methods of N2614
        # (batch C8-27 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.getWhitelisted()',
            ledger['N2614']['java_method'],
        )
        for symbol_name in [
                'source_administration_get_whitelisted_state_input.player_infos',
                'source_administration_get_whitelisted_state_result.whitelisted',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2614']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_get_whitelisted_state',
            ledger['N2614']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationGetWhitelistedProof',
            ledger['N2614']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_get_whitelisted_registration',
                'test_all_c08_administration_get_whitelisted_input_evidence_is_exact',
                'test_administration_get_whitelisted_state',
                'test_reference_graph_and_actual_c08_administration_get_whitelisted',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2614']['tests'])
        for symbol_name in [
                'source_administration_get_whitelisted_state_input.player_infos',
                'source_administration_get_whitelisted_state_result.whitelisted',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_whitelisted_state'))
        self.assertTrue(ledger['N2614']['deferred_exprs'])

    def test_all_c08_administration_get_whitelisted_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_get_whitelisted_state_input.player_infos',
                'source_administration_get_whitelisted_state_result.whitelisted',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_whitelisted_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2614']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_get_whitelisted_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.getWhitelisted() (Administration.java:455-456):
        # the GD function follows the frame of the
        # C8-27 SLOT-A4 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_get_whitelisted_state(player_infos: Array) -> Dictionary:', gd_state)
        self.assertIn('if info.get("whitelisted", false):', gd_state)
        self.assertIn('return {"whitelisted": whitelisted}', gd_state)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_get_whitelisted(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationGetWhitelistedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_GET_WHITELISTED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
