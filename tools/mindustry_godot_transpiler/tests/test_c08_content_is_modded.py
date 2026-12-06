import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
IS_MODDED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentIsModdedProof.gd'

PROOF_KEYS = [
    'is_modded_mod_present_is_true',
    'is_modded_no_mod_is_false',
    'is_modded_result_is_bool',
    'is_modded_returns_one_key_envelope',
    'is_modded_agrees_with_is_vanilla',
    'is_modded_envelope_true_value',
    'is_modded_envelope_false_value',
    'is_modded_deterministic',
]

EXPECTED_EXPRS = [
    '    public boolean isModded(){',
    '        return !isVanilla();',
    '    }',
]


class C08ContentIsModdedTests(unittest.TestCase):
    def test_c08_content_is_modded_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Content.isModded() (Content.java:64-66) is
        # the third of the three bundled methods of
        # N2598 (C8-24 SLOT-C, the Content minfo
        # trio): a pure delegate into isVanilla()
        # on the same object, `return !isVanilla();`
        # -- the GD function delegates into the GD
        # C2 function
        # source_content_is_vanilla_state (same
        # delegate-chain shape as the Map tag-chain
        # N2589). The frame passes only the
        # precomputed bool presence of minfo.mod
        # (ModContentInfo.mod, Content.java:80),
        # never a live ModContentInfo object. This
        # slice is CLEAN -- its body is 0-hit in
        # the ledger, no twin-register, no deferred
        # reserves it. The N2598 ledger entry is
        # shared by all three bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597).
        self.assertIn(
            'Content.isModded()',
            ledger['N2598']['java_method'],
        )
        self.assertIn(
            'source_content_is_modded_state_input.mod_present',
            ledger['N2598']['source_symbols'],
        )
        self.assertIn(
            'source_content_is_modded_state_result.is_modded',
            ledger['N2598']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_is_modded_state',
            ledger['N2598']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentIsModdedProof',
            ledger['N2598']['runtime_proof'],
        )
        for name in [
            'test_c08_content_is_modded_registration',
            'test_all_c08_content_is_modded_input_evidence_is_exact',
            'test_content_is_modded_state',
            'test_reference_graph_and_actual_c08_content_is_modded',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2598']['tests'])
        for symbol_name in [
            'source_content_is_modded_state_input.mod_present',
            'source_content_is_modded_state_result.is_modded',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ctype/Content.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_is_modded_state'))
        self.assertTrue(ledger['N2598']['deferred_exprs'])

    def test_all_c08_content_is_modded_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_content_is_modded_state_input.mod_present',
            'source_content_is_modded_state_result.is_modded',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_is_modded_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/Content.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2598']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_is_modded_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Content.isModded() (Content.java:64-66):
        # a pure delegate into isVanilla() on the
        # same object -- `return !isVanilla();` --
        # the GD function delegates into the GD C2
        # function source_content_is_vanilla_state
        # and negates its "is_vanilla" result (the
        # N2589 Map tag-chain delegate shape: the
        # callee is read through its returned
        # Dictionary, never re-implemented). TRAP:
        # isVanilla() is called on the SAME object
        # (internal virtual dispatch) -- the GD
        # delegate must call C2, not duplicate the
        # bool logic. TRAP (the N2583 lesson): bool
        # != int is a script error in GDScript 4.6,
        # so proofs compare bools with typeof,
        # never `!=`.
        self.assertIn('static func source_content_is_modded_state(mod_present: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"is_modded": not source_content_is_vanilla_state(mod_present)["is_vanilla"]}', registry_state)
        # Java order in Content.java: isVanilla()
        # (59) comes BEFORE isModded() (64), which
        # comes BEFORE Item.isHidden() (Item.java:
        # 67, the first N2583 override), so the GD
        # function lives after
        # source_content_is_vanilla_state (N2598
        # C2) and before
        # source_item_is_hidden_state (N2583),
        # pinned by assertLess both ways.
        self.assertLess(
            registry_state.index('static func source_content_is_vanilla_state('),
            registry_state.index('static func source_content_is_modded_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_is_modded_state('),
            registry_state.index('static func source_item_is_hidden_state('),
        )
        proof = IS_MODDED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_is_modded(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentIsModdedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_IS_MODDED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
