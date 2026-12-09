import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
COPY_ARRAY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemStackCopyArrayProof.gd'

PROOF_KEYS = [
    'copy_array_carries_all_stacks',
    'copy_array_empty',
    'copy_array_elements_independent',
    'copy_array_two_calls_independent',
    'copy_array_amounts_are_int',
    'copy_array_returns_one_key_envelope',
    'copy_array_stateless_across_calls',
    'copy_array_preserves_order',
]

EXPECTED_EXPRS = [
    '    public static ItemStack[] copy(ItemStack[] stacks){',
    '            out[i] = stacks[i].copy();',
    'public class ItemStack implements Comparable<ItemStack>{',
]


class C08ItemStackCopyArrayTests(unittest.TestCase):
    def test_c08_item_stack_copy_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemStack.copy(ItemStack[]) (ItemStack.java:63-69)
        # is the fifth of the five bundled methods of
        # N2624 (C8-28 SLOT-B3, Tier B):
        #     public static ItemStack[] copy(ItemStack[] stacks){
        #         var out = new ItemStack[stacks.length];
        #         for(int i = 0; i < out.length; i++){
        #             out[i] = stacks[i].copy();
        #         }
        #         return out;
        #     }
        # on `public class ItemStack implements
        # Comparable<ItemStack>` (ItemStack.java:7). A
        # NEW array of fresh stack Dictionaries, each
        # element copied through the N2585 no-arg copy
        # (Dictionary duplicate). The GD name is
        # source_item_stack_copy_array_state because
        # source_item_stack_copy_state is already taken
        # by the no-arg copy() (N2585). The N2624
        # ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'ItemStack.copy(ItemStack[])',
            ledger['N2624']['java_method'],
        )
        self.assertIn(
            'source_item_stack_copy_array_state_input.stacks',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'source_item_stack_copy_array_state_result.stacks',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_stack_copy_array_state',
            ledger['N2624']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemStackCopyArrayProof',
            ledger['N2624']['runtime_proof'],
        )
        for name in [
            'test_c08_item_stack_copy_array_registration',
            'test_all_c08_item_stack_copy_array_input_evidence_is_exact',
            'test_item_stack_copy_array_state',
            'test_reference_graph_and_actual_c08_item_stack_copy_array',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2624']['tests'])
        for symbol_name in [
            'source_item_stack_copy_array_state_input.stacks',
            'source_item_stack_copy_array_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_copy_array_state'))
        self.assertTrue(ledger['N2624']['deferred_exprs'])

    def test_all_c08_item_stack_copy_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_item_stack_copy_array_state_input.stacks',
            'source_item_stack_copy_array_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_copy_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2624']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_stack_copy_array_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemStack.copy(ItemStack[]) (ItemStack.java:63-69)
        # builds a NEW array of fresh stack
        # Dictionaries, each element copied through the
        # N2585 no-arg copy (Dictionary duplicate) --
        # in the data frame, an Array of Dictionaries
        # {"item": <name>, "amount": <int>} (the
        # N2457/N2498 Dictionary model). This slice
        # ports ONLY the array copy: the no-arg copy()
        # (ItemStack.java:31-33) already lives in N2585
        # under source_item_stack_copy_state, which is
        # why this function carries the _array suffix.
        self.assertIn('static func source_item_stack_copy_array_state(stacks: Array) -> Dictionary:', registry_state)
        self.assertIn('return {"stacks": copied}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: copy(ItemStack[]) (Java 63-69) sits
        # right after source_item_stack_list_state (Java
        # 55-61) in Java order, before the N2601
        # toString family and before the N2603
        # compareTo family.
        self.assertLess(
            registry_state.index('static func source_item_stack_list_state('),
            registry_state.index('static func source_item_stack_copy_array_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_copy_array_state('),
            registry_state.index('static func source_item_stack_to_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_copy_array_state('),
            registry_state.index('static func source_item_stack_compare_to_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the copy carries every stack, an
        # empty array stays empty, mutating a copied
        # element does not touch the source, two calls
        # return independent arrays, every amount is a
        # real int, the result is a one-key envelope,
        # repeated calls agree, and the element order
        # is preserved.
        proof = COPY_ARRAY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_stack_copy_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemStackCopyArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_STACK_COPY_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
