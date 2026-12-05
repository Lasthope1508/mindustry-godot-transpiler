import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
COPY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemStackCopyProof.gd'

PROOF_KEYS = [
    'copy_carries_both_fields',
    'copy_amount_zero_is_int',
    'copy_item_is_string_amount_is_int',
    'copy_top_level_independent',
    'copy_two_calls_independent',
    'copy_equals_original',
    'copy_returns_one_key_envelope',
    'copy_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public ItemStack copy(){',
    '        return new ItemStack(item, amount);',
    'public class ItemStack implements Comparable<ItemStack>{',
]


class C08ItemStackCopyTests(unittest.TestCase):
    def test_c08_item_stack_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemStack.copy() (ItemStack.java:31-33) is the first
        # of the four bundled methods of N2585 (C8-21 SLOT-C,
        # plan §7.3 -- the whole stack family bundles into
        # one slice number: same GD home, same frame; N2585
        # ports copy + the typed equals overload for both
        # stack classes):
        #     public ItemStack copy(){
        #         return new ItemStack(item, amount);
        #     }
        # on `public class ItemStack implements
        # Comparable<ItemStack>` (ItemStack.java:7). The
        # copy builds a NEW ItemStack from the same item
        # and amount -- in the data frame, a fresh
        # Dictionary {"item": <name>, "amount": <int>}
        # built from the input stack's two fields. The
        # N2585 ledger entry is shared by all four
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N1803/N1807/
        # N2581/N2582/N2583/N2584).
        self.assertIn(
            'ItemStack.copy()',
            ledger['N2585']['java_method'],
        )
        self.assertIn(
            'source_item_stack_copy_state_input.stack',
            ledger['N2585']['source_symbols'],
        )
        self.assertIn(
            'source_item_stack_copy_state_result.copy',
            ledger['N2585']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_stack_copy_state',
            ledger['N2585']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemStackCopyProof',
            ledger['N2585']['runtime_proof'],
        )
        for name in [
            'test_c08_item_stack_copy_registration',
            'test_all_c08_item_stack_copy_input_evidence_is_exact',
            'test_item_stack_copy_state',
            'test_reference_graph_and_actual_c08_item_stack_copy',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2585']['tests'])
        for symbol_name in [
            'source_item_stack_copy_state_input.stack',
            'source_item_stack_copy_state_result.copy',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_copy_state'))
        self.assertTrue(ledger['N2585']['deferred_exprs'])

    def test_all_c08_item_stack_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_item_stack_copy_state_input.stack',
            'source_item_stack_copy_state_result.copy',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2585']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_stack_copy_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemStack.copy() (ItemStack.java:31-33) builds a
        # NEW stack from the same item and amount -- in
        # the data frame, a fresh top-level Dictionary
        # {"item": <name>, "amount": <int>} built from
        # the input stack's two fields (the N2457/N2498
        # Dictionary model: item is the content name,
        # amount is a real int). The item and amount
        # are values, not references, so the fresh
        # Dictionary is a full copy in observable terms
        # (the shared Item reference of Java `new
        # ItemStack(item, amount)` is unobservable:
        # content is unique by name). This slice ports
        # ONLY copy: it does NOT touch equals(Object)
        # (ItemStack.java:77-79, a different method).
        self.assertIn('static func source_item_stack_copy_state(stack: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return {"copy": copy}', registry_state)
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
            registry_state.index('static func source_status_effect_to_string_state('),
            registry_state.index('static func source_item_stack_copy_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_copy_state('),
            registry_state.index('static func source_item_stack_equals_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_copy_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the copy carries both fields, amount
        # 0 stays a real int, the item is a real
        # String and the amount a real int, mutating
        # the copy does not touch the input, two calls
        # return independent dictionaries, the copy
        # equals the original per N2585 equals, the
        # result is a one-key envelope, and repeated
        # calls agree.
        proof = COPY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_stack_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemStackCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_STACK_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
