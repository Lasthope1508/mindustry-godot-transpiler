import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
MULT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemStackMultProof.gd'

PROOF_KEYS = [
    'mult_scales_amounts',
    'mult_rounds_half_up',
    'mult_zero_factor',
    'mult_empty_array',
    'mult_preserves_items',
    'mult_amounts_are_int',
    'mult_returns_one_key_envelope',
    'mult_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static ItemStack[] mult(ItemStack[] stacks, float amount){',
    '            copy[i] = new ItemStack(stacks[i].item, Mathf.round(stacks[i].amount * amount));',
    'public class ItemStack implements Comparable<ItemStack>{',
]


class C08ItemStackMultTests(unittest.TestCase):
    def test_c08_item_stack_mult_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemStack.mult(ItemStack[], float)
        # (ItemStack.java:39-45) is the second of the
        # five bundled methods of N2624 (C8-28 SLOT-B3,
        # Tier B):
        #     public static ItemStack[] mult(ItemStack[] stacks, float amount){
        #         var copy = new ItemStack[stacks.length];
        #         for(int i = 0; i < copy.length; i++){
        #             copy[i] = new ItemStack(stacks[i].item, Mathf.round(stacks[i].amount * amount));
        #         }
        #         return copy;
        #     }
        # on `public class ItemStack implements
        # Comparable<ItemStack>` (ItemStack.java:7). A
        # NEW array of fresh stack Dictionaries, each
        # amount scaled by the factor and rounded with
        # arc Mathf.round (the N2457/N2498 Dictionary
        # model). The N2624 ledger entry is shared by
        # all five bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'ItemStack.mult(ItemStack[], float)',
            ledger['N2624']['java_method'],
        )
        self.assertIn(
            'source_item_stack_mult_state_input.stacks',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'source_item_stack_mult_state_input.factor',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'source_item_stack_mult_state_result.stacks',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_stack_mult_state',
            ledger['N2624']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemStackMultProof',
            ledger['N2624']['runtime_proof'],
        )
        for name in [
            'test_c08_item_stack_mult_registration',
            'test_all_c08_item_stack_mult_input_evidence_is_exact',
            'test_item_stack_mult_state',
            'test_reference_graph_and_actual_c08_item_stack_mult',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2624']['tests'])
        for symbol_name in [
            'source_item_stack_mult_state_input.stacks',
            'source_item_stack_mult_state_input.factor',
            'source_item_stack_mult_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_mult_state'))
        self.assertTrue(ledger['N2624']['deferred_exprs'])

    def test_all_c08_item_stack_mult_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_item_stack_mult_state_input.stacks',
            'source_item_stack_mult_state_input.factor',
            'source_item_stack_mult_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_mult_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2624']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_stack_mult_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemStack.mult(ItemStack[], float)
        # (ItemStack.java:39-45) builds a NEW array of
        # fresh stack Dictionaries, each amount scaled
        # by the factor and rounded with arc
        # Mathf.round -- in the data frame, GD roundi
        # on the float product (the N2457/N2498
        # Dictionary model: item is the content name,
        # amount is a real int). This slice ports ONLY
        # mult among the array builders: it does NOT
        # touch equals(Object) (ItemStack.java:77-79,
        # a different method).
        self.assertIn('static func source_item_stack_mult_state(stacks: Array, factor: float) -> Dictionary:', registry_state)
        self.assertIn('return {"stacks": scaled}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: mult (Java 39-45) sits right after
        # source_item_stack_equals_state (Java 35-37)
        # in Java order, before source_item_stack_with_state
        # (Java 47-53) and before the N2601 toString family.
        self.assertLess(
            registry_state.index('static func source_item_stack_equals_state('),
            registry_state.index('static func source_item_stack_mult_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_mult_state('),
            registry_state.index('static func source_item_stack_with_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_mult_state('),
            registry_state.index('static func source_item_stack_to_string_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the amounts scale, a half rounds up
        # (arc Mathf.round == GD roundi for positive
        # amounts), a zero factor zeroes every amount,
        # an empty array stays empty, the item names
        # are unchanged, every amount is a real int,
        # the result is a one-key envelope, and
        # repeated calls agree.
        proof = MULT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_stack_mult(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemStackMultProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_STACK_MULT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
