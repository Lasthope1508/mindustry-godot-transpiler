import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SET_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemStackSetProof.gd'

PROOF_KEYS = [
    'set_carries_item_and_amount',
    'set_amount_zero_is_int',
    'set_item_is_string_amount_is_int',
    'set_returns_one_key_envelope',
    'set_stateless_across_calls',
    'set_replaces_both_fields',
    'set_negative_amount_preserved',
    'set_stack_has_two_keys',
]

EXPECTED_EXPRS = [
    '    public ItemStack set(Item item, int amount){',
    '        this.item = item;',
    '        this.amount = amount;',
    '        return this;',
    'public class ItemStack implements Comparable<ItemStack>{',
]


class C08ItemStackSetTests(unittest.TestCase):
    def test_c08_item_stack_set_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemStack.set(Item, int) (ItemStack.java:25-29) is the
        # first of the five bundled methods of N2624 (C8-28
        # SLOT-B3, Tier B -- the ItemStack helpers bundle
        # into one slice number: same GD home, same frame;
        # N2624 ports set + mult + with + list +
        # copy(ItemStack[])):
        #     public ItemStack set(Item item, int amount){
        #         this.item = item;
        #         this.amount = amount;
        #         return this;
        #     }
        # on `public class ItemStack implements
        # Comparable<ItemStack>` (ItemStack.java:7). Java
        # MUTATES the receiver and returns this; the GD
        # frame returns a FRESH Dictionary {"item":
        # <name>, "amount": <int>} (the C8-25 G5
        # decision -- the mutation is unobservable in
        # the value frame). The N2624 ledger entry is
        # shared by all five bundled methods, so this
        # test asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'ItemStack.set(Item, int)',
            ledger['N2624']['java_method'],
        )
        self.assertIn(
            'source_item_stack_set_state_input.item_name',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'source_item_stack_set_state_input.amount',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'source_item_stack_set_state_result.stack',
            ledger['N2624']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_stack_set_state',
            ledger['N2624']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemStackSetProof',
            ledger['N2624']['runtime_proof'],
        )
        for name in [
            'test_c08_item_stack_set_registration',
            'test_all_c08_item_stack_set_input_evidence_is_exact',
            'test_item_stack_set_state',
            'test_reference_graph_and_actual_c08_item_stack_set',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2624']['tests'])
        for symbol_name in [
            'source_item_stack_set_state_input.item_name',
            'source_item_stack_set_state_input.amount',
            'source_item_stack_set_state_result.stack',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_set_state'))
        self.assertTrue(ledger['N2624']['deferred_exprs'])

    def test_all_c08_item_stack_set_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_item_stack_set_state_input.item_name',
            'source_item_stack_set_state_input.amount',
            'source_item_stack_set_state_result.stack',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_stack_set_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2624']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_stack_set_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemStack.set(Item, int) (ItemStack.java:25-29)
        # assigns both fields and returns this -- in the
        # data frame, a fresh top-level Dictionary
        # {"item": <name>, "amount": <int>} built from
        # the two precomputed inputs (the N2457/N2498
        # Dictionary model: item is the content name,
        # amount is a real int). The Java mutation is
        # unobservable in the value frame (C8-25 G5),
        # so set takes no stack input at all. This
        # slice ports ONLY set among the ItemStack
        # mutators: it does NOT touch equals(Object)
        # (ItemStack.java:77-79, a different method).
        self.assertIn('static func source_item_stack_set_state(item_name: String, amount: int) -> Dictionary:', registry_state)
        self.assertIn('return {"stack": stack}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: set (Java 25-29) sits right before
        # source_item_stack_copy_state (Java 31-33) --
        # set is the first ItemStack method in Java
        # order, after source_status_effect_to_string_state
        # (N2584, closes the toString family).
        self.assertLess(
            registry_state.index('static func source_status_effect_to_string_state('),
            registry_state.index('static func source_item_stack_set_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_stack_set_state('),
            registry_state.index('static func source_item_stack_copy_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the set carries both fields, amount
        # 0 stays a real int, the item is a real
        # String and the amount a real int, the
        # result is a one-key envelope, repeated calls
        # agree, both fields are replaced at once, a
        # negative amount is kept verbatim, and the
        # stack has exactly two keys.
        proof = SET_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_stack_set(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemStackSetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_STACK_SET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
