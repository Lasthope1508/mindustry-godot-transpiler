import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
EQUALS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidStackEqualsProof.gd'

PROOF_KEYS = [
    'equals_identical_fields_true',
    'equals_same_dict_true',
    'equals_null_and_wrong_type_false',
    'equals_liquid_diff_false',
    'equals_amount_diff_false',
    'equals_negative_zero_amount_equal',
    'equals_nan_amount_not_equal',
    'equals_returns_bool_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public boolean equals(LiquidStack other){',
    '        return other != null && other.liquid == liquid && other.amount == amount;',
    'public class LiquidStack implements Comparable<LiquidStack>{',
]


class C08LiquidStackEqualsTests(unittest.TestCase):
    def test_c08_liquid_stack_equals_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LiquidStack.equals(LiquidStack) (LiquidStack.java:
        # 33-35) is the fourth of the four bundled methods
        # of N2585 (C8-21 SLOT-C, plan §7.3 -- the whole
        # stack family bundles into one slice number:
        # same GD home, same frame; N2585 ports copy +
        # the typed equals overload for both stack
        # classes):
        #     public boolean equals(LiquidStack other){
        #         return other != null && other.liquid == liquid && other.amount == amount;
        #     }
        # on `public class LiquidStack implements
        # Comparable<LiquidStack>` (LiquidStack.java:6).
        # `other.liquid == liquid` is Java reference
        # identity; content is unique by name, so the
        # data frame compares the liquid names (the N2457
        # Dictionary model). The amount uses Java plain
        # float `==` (NOT Float.compare): NaN != NaN and
        # -0.0 == 0.0, and GD `==` on float has exactly
        # those semantics -- the N2457 _float_compare
        # helper is NOT used here. The N2585 ledger entry
        # is shared by all four bundled methods, so this
        # test asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of N1800/N1803/
        # N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'LiquidStack.equals(LiquidStack)',
            ledger['N2585']['java_method'],
        )
        self.assertIn(
            'source_liquid_stack_equals_state_input.stack',
            ledger['N2585']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_stack_equals_state_input.other',
            ledger['N2585']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_stack_equals_state_result.equals',
            ledger['N2585']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_stack_equals_state',
            ledger['N2585']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidStackEqualsProof',
            ledger['N2585']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_stack_equals_registration',
            'test_all_c08_liquid_stack_equals_input_evidence_is_exact',
            'test_liquid_stack_equals_state',
            'test_reference_graph_and_actual_c08_liquid_stack_equals',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2585']['tests'])
        for symbol_name in [
            'source_liquid_stack_equals_state_input.stack',
            'source_liquid_stack_equals_state_input.other',
            'source_liquid_stack_equals_state_result.equals',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_stack_equals_state'))
        self.assertTrue(ledger['N2585']['deferred_exprs'])

    def test_all_c08_liquid_stack_equals_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_liquid_stack_equals_state_input.stack',
            'source_liquid_stack_equals_state_input.other',
            'source_liquid_stack_equals_state_result.equals',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_stack_equals_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/LiquidStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2585']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_stack_equals_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # LiquidStack.equals(LiquidStack) (LiquidStack.java:
        # 33-35) compares the liquid (by identity in Java,
        # by content name in the data frame -- content is
        # unique by name) and the amount (plain float
        # `==`). The type guard comes first (the N2457
        # precedent): a null or non-Dictionary other is
        # never equal, because `==` against a
        # non-Dictionary is an invalid operation in
        # GDScript. Plain float `==` gives NaN != NaN and
        # -0.0 == 0.0, exactly as Java -- the N2457
        # _float_compare helper (Float.compare semantics)
        # is deliberately NOT used here. This slice ports
        # ONLY the typed overload: it does NOT touch
        # equals(Object) (LiquidStack.java:67-71, a
        # different method with a `this == o` shortcut).
        self.assertIn('static func source_liquid_stack_equals_state(stack: Dictionary, other: Variant) -> Dictionary:', registry_state)
        self.assertIn('if not (other is Dictionary):', registry_state)
        self.assertIn('return {"equals": false}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the four N2585 functions sit right
        # after source_status_effect_to_string_state
        # (N2584, closes the toString family) in Java
        # order ItemStack.copy -> ItemStack.equals ->
        # LiquidStack.copy -> LiquidStack.equals, before
        # transformName.
        self.assertLess(
            registry_state.index('static func source_liquid_stack_copy_state('),
            registry_state.index('static func source_liquid_stack_equals_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_stack_equals_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): identical fields are equal, a stack
        # equals itself, null and wrong types are
        # never equal, a different liquid or amount is
        # not equal, -0.0 amount equals 0.0 (plain
        # ==), NaN amount never equals NaN (plain ==),
        # and the result is a one-key envelope carrying
        # a real bool.
        proof = EQUALS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_stack_equals(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidStackEqualsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_STACK_EQUALS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
