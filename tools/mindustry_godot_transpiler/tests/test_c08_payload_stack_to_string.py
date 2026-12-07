import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
TO_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadStackToStringProof.gd'

PROOF_KEYS = [
    'to_string_router_one',
    'to_string_keeps_legacy_block_stack_literal',
    'to_string_amount_zero',
    'to_string_large_amount',
    'to_string_result_is_string',
    'to_string_item_name_verbatim',
    'to_string_returns_one_key_envelope',
    'to_string_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public String toString(){',
    '        return "BlockStack{" +',
    '        "item=" + item +',
    '        ", amount=" + amount +',
    "        '}';",
    'public class PayloadStack implements Comparable<PayloadStack>{',
]


class C08PayloadStackToStringTests(unittest.TestCase):
    def test_c08_payload_stack_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PayloadStack.toString() (PayloadStack.java:
        # 50-55) is the third of the three bundled
        # methods of N2601 (C8-25 SLOT-A):
        #     public String toString(){
        #         return "BlockStack{" +
        #         "item=" + item +
        #         ", amount=" + amount +
        #         '}';
        #     }
        # on `public class PayloadStack implements
        # Comparable<PayloadStack>` (PayloadStack.
        # java:6). The class was renamed from
        # BlockStack to PayloadStack but the toString
        # keeps the legacy "BlockStack{" literal --
        # it is NOT corrected here. The item is an
        # UnlockableContent (PayloadStack.java:8)
        # printed through MappableContent.toString()
        # = name -- that toString is twin-pending
        # (N1784) and NOT ported here; the frame
        # carries the precomputed name. The N2601
        # ledger entry is shared by all three bundled
        # methods ("; " separator precedent of
        # N1800/N2585/N2599).
        self.assertIn(
            'PayloadStack.toString()',
            ledger['N2601']['java_method'],
        )
        self.assertIn(
            'source_payload_stack_to_string_state_input.item_name',
            ledger['N2601']['source_symbols'],
        )
        self.assertIn(
            'source_payload_stack_to_string_state_input.amount',
            ledger['N2601']['source_symbols'],
        )
        self.assertIn(
            'source_payload_stack_to_string_state_result.to_string',
            ledger['N2601']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_payload_stack_to_string_state',
            ledger['N2601']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PayloadStackToStringProof',
            ledger['N2601']['runtime_proof'],
        )
        for name in [
            'test_c08_payload_stack_to_string_registration',
            'test_all_c08_payload_stack_to_string_input_evidence_is_exact',
            'test_payload_stack_to_string_state',
            'test_reference_graph_and_actual_c08_payload_stack_to_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2601']['tests'])
        for symbol_name in [
            'source_payload_stack_to_string_state_input.item_name',
            'source_payload_stack_to_string_state_input.amount',
            'source_payload_stack_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_stack_to_string_state'))
        self.assertTrue(ledger['N2601']['deferred_exprs'])

    def test_all_c08_payload_stack_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_payload_stack_to_string_state_input.item_name',
            'source_payload_stack_to_string_state_input.amount',
            'source_payload_stack_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_stack_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2601']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_stack_to_string_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # PayloadStack.toString() (PayloadStack.java:
        # 50-55) renders the braced form with the
        # legacy "BlockStack{" literal -- the class
        # was renamed but the string was not, and this
        # slice preserves it verbatim. The item prints
        # through MappableContent.toString() = name
        # (twin-pending N1784, NOT ported here); the
        # frame carries the precomputed name plus the
        # int amount.
        self.assertIn('static func source_payload_stack_to_string_state(item_name: String, amount: int) -> Dictionary:', registry_state)
        self.assertIn('return {"to_string": "BlockStack{item=" + item_name + ", amount=" + str(amount) + "}"}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the three N2601 functions sit
        # right after the N2585 stack family in bundle
        # order ItemStack -> LiquidStack -> PayloadStack,
        # before source_planet_has_grid_state (N2586).
        self.assertLess(
            registry_state.index('static func source_liquid_stack_to_string_state('),
            registry_state.index('static func source_payload_stack_to_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_stack_to_string_state('),
            registry_state.index('static func source_planet_has_grid_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the default router stack renders
        # with the legacy literal, the literal is
        # pinned against the class name, amount 0 and
        # a large amount render plainly, the result
        # is a real String, the item name passes
        # through verbatim, the result is a one-key
        # envelope, and repeated calls agree.
        proof = TO_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_stack_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadStackToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_STACK_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
