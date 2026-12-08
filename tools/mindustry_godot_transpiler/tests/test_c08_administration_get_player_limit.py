import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationGetPlayerLimitProof.gd'

PROOF_KEYS = [
    'player_limit_stored_when_present',
    'player_limit_default_30_when_absent_headless',
    'player_limit_default_0_when_absent_not_headless',
    'player_limit_returns_one_key_envelope',
    'player_limit_result_has_player_limit_key',
    'player_limit_deterministic',
    'player_limit_stateless_across_calls',
    'player_limit_output_is_int',
]

EXPECTED_EXPRS = [
    '    public int getPlayerLimit(){',
    '        return Core.settings.getInt("playerlimit", headless ? 30 : 0);',
    'public class Administration{',
]


class C08AdministrationGetPlayerLimitTests(unittest.TestCase):
    def test_c08_administration_get_player_limit_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.getPlayerLimit() (Administration.java:190-192) is one of
        # the fifteen bundled methods of N2616
        # (batch C8-28 SLOT-A1, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.getPlayerLimit()',
            ledger['N2616']['java_method'],
        )
        for symbol_name in [
                'source_administration_get_player_limit_state_input.stored_present',
                'source_administration_get_player_limit_state_input.stored_value',
                'source_administration_get_player_limit_state_input.headless',
                'source_administration_get_player_limit_state_result.player_limit',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2616']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_get_player_limit_state',
            ledger['N2616']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationGetPlayerLimitProof',
            ledger['N2616']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_get_player_limit_registration',
                'test_all_c08_administration_get_player_limit_input_evidence_is_exact',
                'test_administration_get_player_limit_state',
                'test_reference_graph_and_actual_c08_administration_get_player_limit',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2616']['tests'])
        for symbol_name in [
                'source_administration_get_player_limit_state_input.stored_present',
                'source_administration_get_player_limit_state_input.stored_value',
                'source_administration_get_player_limit_state_input.headless',
                'source_administration_get_player_limit_state_result.player_limit',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_player_limit_state'))
        self.assertTrue(ledger['N2616']['deferred_exprs'])

    def test_all_c08_administration_get_player_limit_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_get_player_limit_state_input.stored_present',
                'source_administration_get_player_limit_state_input.stored_value',
                'source_administration_get_player_limit_state_input.headless',
                'source_administration_get_player_limit_state_result.player_limit',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_player_limit_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2616']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_get_player_limit_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.getPlayerLimit() (Administration.java:190-192):
        # the GD function follows the frame of the
        # C8-26 SLOT-A6 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_get_player_limit_state(stored_present: bool, stored_value: int, headless: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"player_limit": stored_value if stored_present else (30 if headless else 0)}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_is_subnet_banned_state('), gd_state.index('static func source_administration_get_player_limit_state('))

        self.assertLess(gd_state.index('static func source_administration_get_player_limit_state('), gd_state.index('static func source_administration_get_whitelisted_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_get_player_limit(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationGetPlayerLimitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_GET_PLAYER_LIMIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
