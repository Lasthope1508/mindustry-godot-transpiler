import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsHasContentErrorsProof.gd'

PROOF_KEYS = [
    'has_content_errors_true_when_mod_errors',
    'has_content_errors_true_when_scripts_errored',
    'has_content_errors_false_when_clean',
    'has_content_errors_returns_one_key_envelope',
    'has_content_errors_result_has_has_content_errors_key',
    'has_content_errors_deterministic',
    'has_content_errors_stateless_across_calls',
    'has_content_errors_output_is_bool',
]

EXPECTED_EXPRS = [
    '    public boolean hasContentErrors(){',
    '        return mods.contains(LoadedMod::hasContentErrors) || (scripts != null && scripts.hasErrored());',
    'public class Mods implements Loadable{',
]


class C08ModsHasContentErrorsTests(unittest.TestCase):
    def test_c08_mods_has_content_errors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.hasContentErrors() (Mods.java:845-847) is one of the
        # eight bundled methods of N2618 (batch
        # C8-28 SLOT-A3, Tier A). Frame: the GD
        # function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Mods.hasContentErrors()',
            ledger['N2618']['java_method'],
        )
        for symbol_name in [
                'source_mods_has_content_errors_state_input.any_mod_has_errors',
                'source_mods_has_content_errors_state_input.scripts_present',
                'source_mods_has_content_errors_state_input.scripts_errored',
                'source_mods_has_content_errors_state_result.has_content_errors',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2618']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_has_content_errors_state',
            ledger['N2618']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsHasContentErrorsProof',
            ledger['N2618']['runtime_proof'],
        )
        for name in [
                'test_c08_mods_has_content_errors_registration',
                'test_all_c08_mods_has_content_errors_input_evidence_is_exact',
                'test_mods_has_content_errors_state',
                'test_reference_graph_and_actual_c08_mods_has_content_errors',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2618']['tests'])
        for symbol_name in [
                'source_mods_has_content_errors_state_input.any_mod_has_errors',
                'source_mods_has_content_errors_state_input.scripts_present',
                'source_mods_has_content_errors_state_input.scripts_errored',
                'source_mods_has_content_errors_state_result.has_content_errors',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_has_content_errors_state'))
        self.assertTrue(ledger['N2618']['deferred_exprs'])

    def test_all_c08_mods_has_content_errors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_mods_has_content_errors_state_input.any_mod_has_errors',
                'source_mods_has_content_errors_state_input.scripts_present',
                'source_mods_has_content_errors_state_input.scripts_errored',
                'source_mods_has_content_errors_state_result.has_content_errors',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_has_content_errors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2618']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_has_content_errors_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # Mods.hasContentErrors() (Mods.java:845-847):
        # the GD function follows the frame of the
        # C8-26 SLOT-A8 draft: precomputed values
        # in, result envelope out. Function order in
        # the GD file follows the Java order.
        self.assertIn('static func source_mods_has_content_errors_state(any_mod_has_errors: bool, scripts_present: bool, scripts_errored: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"has_content_errors": any_mod_has_errors or (scripts_present and scripts_errored)}', gd_state)
        self.assertLess(gd_state.index('static func source_mods_locate_mod_state('), gd_state.index('static func source_mods_has_content_errors_state('))
        self.assertLess(gd_state.index('static func source_mods_has_content_errors_state('), gd_state.index('static func source_mods_get_mod_strings_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_has_content_errors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsHasContentErrorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_HAS_CONTENT_ERRORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
