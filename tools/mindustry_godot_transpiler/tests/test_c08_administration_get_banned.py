import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationGetBannedProof.gd'

PROOF_KEYS = [
    'banned_filters_by_banned_flag',
    'banned_empty_when_none_banned',
    'banned_returns_one_key_envelope',
    'banned_result_has_banned_key',
    'banned_deterministic',
    'banned_stateless_across_calls',
    'banned_output_is_array',
    'banned_envelope_keys_exact',
]

EXPECTED_EXPRS = [
    '    public Seq<PlayerInfo> getBanned(){',
    '        Seq<PlayerInfo> result = new Seq<>();',
    '            if(info.banned){',
    '        return result;',
    'public class Administration{',
]


class C08AdministrationGetBannedTests(unittest.TestCase):
    def test_c08_administration_get_banned_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.getBanned() (Administration.java:307-314) is one of
        # the six bundled methods of N2660
        # (batch C8-36 SLOT-B9, Tier B). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.getBanned()',
            ledger['N2660']['java_method'],
        )
        for symbol_name in [
                'source_administration_get_banned_state_input.player_infos',
                'source_administration_get_banned_state_result.banned',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2660']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_get_banned_state',
            ledger['N2660']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationGetBannedProof',
            ledger['N2660']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_get_banned_registration',
                'test_all_c08_administration_get_banned_input_evidence_is_exact',
                'test_administration_get_banned_state',
                'test_reference_graph_and_actual_c08_administration_get_banned',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2660']['tests'])
        for symbol_name in [
                'source_administration_get_banned_state_input.player_infos',
                'source_administration_get_banned_state_result.banned',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_banned_state'))
        self.assertTrue(ledger['N2660']['deferred_exprs'])

    def test_all_c08_administration_get_banned_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_get_banned_state_input.player_infos',
                'source_administration_get_banned_state_result.banned',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_banned_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2660']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_get_banned_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.getBanned() (Administration.java:307-314):
        # the GD function follows the frame of the
        # C8-30 SLOT-B9 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_get_banned_state(player_infos: Array) -> Dictionary:', gd_state)
        self.assertIn('return {"banned": banned}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_get_admins_state('), gd_state.index('static func source_administration_get_banned_state('))
        self.assertLess(gd_state.index('static func source_administration_get_banned_state('), gd_state.index('static func source_administration_get_banned_ips_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_get_banned(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationGetBannedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_GET_BANNED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
