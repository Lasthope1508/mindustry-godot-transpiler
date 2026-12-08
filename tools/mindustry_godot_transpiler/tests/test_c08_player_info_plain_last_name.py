import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
C08PlayerInfoPlainLastNameProof_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlayerInfoPlainLastNameProof.gd'

PROOF_KEYS = [
    'plain_last_name_strips_named_color',
    'plain_last_name_strips_hex',
    'plain_last_name_strips_pop',
    'plain_last_name_keeps_unknown_name',
    'plain_last_name_keeps_trailing_bracket',
    'plain_last_name_escapes_double_bracket',
    'plain_last_name_strips_lowercase_name',
    'plain_last_name_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '        public String plainLastName(){',
    '            return Strings.stripColors(lastName);',
    '    public static class PlayerInfo implements Serializable{',
]


class C08PlayerInfoPlainLastNameTests(unittest.TestCase):
    def test_c08_player_info_plain_last_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PlayerInfo.plainLastName()
        # (Administration.java:640-642, inner class
        # PlayerInfo) is one of the four bundled methods
        # of N2626 (C8-28 SLOT-B5, Tier B):
        #        public String plainLastName(){
        #            return Strings.stripColors(lastName);
        #        }
        # A pure delegate into arc Strings.stripColors
        # (Strings.java:190-213 + parseColorMarkup) with
        # the lastName field precomputed as input. The
        # N2626 ledger entry is shared by all four
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the combined
        # entry (combined java_method, godot_owner and
        # runtime_proof use the "; " separator precedent
        # of N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'PlayerInfo.plainLastName()',
            ledger['N2626']['java_method'],
        )
        self.assertIn(
            'source_player_info_plain_last_name_state_input.last_name',
            ledger['N2626']['source_symbols'],
        )
        self.assertIn(
            'source_player_info_plain_last_name_state_result.plain_last_name',
            ledger['N2626']['source_symbols'],
        )
        self.assertIn(
            'SourceAdministrationState.source_player_info_plain_last_name_state',
            ledger['N2626']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlayerInfoPlainLastNameProof',
            ledger['N2626']['runtime_proof'],
        )
        for name in [
            'test_c08_player_info_plain_last_name_registration',
            'test_all_c08_player_info_plain_last_name_input_evidence_is_exact',
            'test_player_info_plain_last_name_state',
            'test_reference_graph_and_actual_c08_player_info_plain_last_name',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2626']['tests'])
        for symbol_name in [
            'source_player_info_plain_last_name_state_input.last_name',
            'source_player_info_plain_last_name_state_result.plain_last_name',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_player_info_plain_last_name_state'))
        self.assertTrue(ledger['N2626']['deferred_exprs'])

    def test_all_c08_player_info_plain_last_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_player_info_plain_last_name_state_input.last_name',
            'source_player_info_plain_last_name_state_result.plain_last_name',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_player_info_plain_last_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2626']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_player_info_plain_last_name_state(self):
        administration_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # PlayerInfo.plainLastName()
        # (Administration.java:640-642): a pure delegate
        # into strip_colors(lastName) -- the lastName
        # field is precomputed by the frame. This slice
        # ports ONLY this method among the PlayerInfo
        # family.
        self.assertIn('static func source_player_info_plain_last_name_state(last_name: String) -> Dictionary:', administration_state)
        self.assertIn('return {"plain_last_name": _strip_colors(last_name)}', administration_state)
        # Placement: PlayerInfo (Administration.java:616)
        # comes after Config (Administration.java:509),
        # so plainLastName sits after the last Config
        # function (config_is_default) at the end of
        # the file in Java order.
        self.assertLess(
            administration_state.index('static func source_administration_config_is_default_state('),
            administration_state.index('static func source_player_info_plain_last_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the proof keys below pin every
        # branch of the stripColors spec (C8-25 7.1).
        proof = C08PlayerInfoPlainLastNameProof_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_player_info_plain_last_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlayerInfoPlainLastNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLAYER_INFO_PLAIN_LAST_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
