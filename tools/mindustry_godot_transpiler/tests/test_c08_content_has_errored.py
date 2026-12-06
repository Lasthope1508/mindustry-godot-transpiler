import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
HAS_ERRORED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentHasErroredProof.gd'

PROOF_KEYS = [
    'has_errored_error_present_is_true',
    'has_errored_no_error_is_false',
    'has_errored_result_is_bool',
    'has_errored_returns_one_key_envelope',
    'has_errored_envelope_true_value',
    'has_errored_envelope_false_value',
    'has_errored_true_deterministic',
    'has_errored_false_deterministic',
]

EXPECTED_EXPRS = [
    '    public boolean hasErrored(){',
    '        return minfo.error != null;',
    '    }',
]


class C08ContentHasErroredTests(unittest.TestCase):
    def test_c08_content_has_errored_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Content.hasErrored() (Content.java:54-56) is
        # the first of the three bundled methods of
        # N2598 (C8-24 SLOT-C, the Content minfo
        # trio): a pure field-presence read, `return
        # minfo.error != null;` -- the frame passes
        # only the precomputed bool presence of
        # minfo.error (ModContentInfo.error,
        # Content.java:83), never a live
        # ModContentInfo object. This slice is CLEAN
        # -- its body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        # The N2598 ledger entry is shared by all
        # three bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597).
        self.assertIn(
            'Content.hasErrored()',
            ledger['N2598']['java_method'],
        )
        self.assertIn(
            'source_content_has_errored_state_input.error_present',
            ledger['N2598']['source_symbols'],
        )
        self.assertIn(
            'source_content_has_errored_state_result.has_errored',
            ledger['N2598']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_has_errored_state',
            ledger['N2598']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentHasErroredProof',
            ledger['N2598']['runtime_proof'],
        )
        for name in [
            'test_c08_content_has_errored_registration',
            'test_all_c08_content_has_errored_input_evidence_is_exact',
            'test_content_has_errored_state',
            'test_reference_graph_and_actual_c08_content_has_errored',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2598']['tests'])
        for symbol_name in [
            'source_content_has_errored_state_input.error_present',
            'source_content_has_errored_state_result.has_errored',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ctype/Content.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_has_errored_state'))
        self.assertTrue(ledger['N2598']['deferred_exprs'])

    def test_all_c08_content_has_errored_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_content_has_errored_state_input.error_present',
            'source_content_has_errored_state_result.has_errored',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_has_errored_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/Content.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2598']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_has_errored_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Content.hasErrored() (Content.java:54-56):
        # a pure field-presence read -- `return
        # minfo.error != null;` -- the GD function
        # takes the precomputed bool
        # `error_present` and returns it unchanged
        # in the one-key envelope {"has_errored":
        # ...}. TRAP: minfo is a FIELD of Content
        # (Content.java:16), NOT a parameter -- no
        # ModContentInfo object is ever passed.
        # TRAP (the N2583 lesson): bool != int is a
        # script error in GDScript 4.6, so proofs
        # compare bools with typeof, never `!=`.
        self.assertIn('static func source_content_has_errored_state(error_present: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"has_errored": error_present}', registry_state)
        # Java order in Content.java: the abstract
        # getContentType() decl (29) comes BEFORE
        # hasErrored() (54), which comes BEFORE
        # isVanilla() (59), so the GD function
        # lives after
        # source_planet_get_content_type_state
        # (N2582, the last getContentType override)
        # and before
        # source_content_is_vanilla_state (N2598
        # C2), pinned by assertLess both ways.
        self.assertLess(
            registry_state.index('static func source_planet_get_content_type_state('),
            registry_state.index('static func source_content_has_errored_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_has_errored_state('),
            registry_state.index('static func source_content_is_vanilla_state('),
        )
        proof = HAS_ERRORED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_has_errored(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentHasErroredProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_HAS_ERRORED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
