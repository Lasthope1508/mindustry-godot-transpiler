import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
COMPARE_TO_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadStackCompareToProof.gd'

PROOF_KEYS = [
    'payload_stack_compare_to_greater_returns_one',
    'payload_stack_compare_to_smaller_returns_minus_one',
    'payload_stack_compare_to_equal_returns_zero',
    'payload_stack_compare_to_result_is_int',
    'payload_stack_compare_to_matches_content_compare_to',
    'payload_stack_compare_to_negative_ids_follow_order',
    'payload_stack_compare_to_returns_one_key_envelope',
    'payload_stack_compare_to_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public int compareTo(PayloadStack stack){',
    '        return item.compareTo(stack.item);',
    'public class PayloadStack implements Comparable<PayloadStack>{',
]


class C08PayloadStackCompareToTests(unittest.TestCase):
    def test_c08_payload_stack_compare_to_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PayloadStack.compareTo(PayloadStack)
        # (PayloadStack.java:40-42) is the fourth of
        # the four bundled methods of N2603 (C8-25
        # SLOT-C, plan §7.3 -- the whole compareTo
        # family bundles into one slice number:
        # Content.compareTo is the callee and the
        # three stack compareTo methods delegate into
        # it):
        #     public int compareTo(PayloadStack stack){
        #         return item.compareTo(stack.item);
        #     }
        # on `public class PayloadStack implements
        # Comparable<PayloadStack>` (PayloadStack.
        # java:8). The item is an UnlockableContent;
        # neither UnlockableContent nor
        # MappableContent overrides compareTo, so the
        # call lands on Content.compareTo (Content.
        # java:69-71); the frame carries the
        # precomputed content ids of both items. The
        # N2603 ledger entry is shared by all four
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N2585/N2601).
        self.assertIn(
            'PayloadStack.compareTo(PayloadStack)',
            ledger['N2603']['java_method'],
        )
        self.assertIn(
            'source_payload_stack_compare_to_state_input.item_id',
            ledger['N2603']['source_symbols'],
        )
        self.assertIn(
            'source_payload_stack_compare_to_state_input.other_item_id',
            ledger['N2603']['source_symbols'],
        )
        self.assertIn(
            'source_payload_stack_compare_to_state_result.compare_to',
            ledger['N2603']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_payload_stack_compare_to_state',
            ledger['N2603']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PayloadStackCompareToProof',
            ledger['N2603']['runtime_proof'],
        )
        for name in [
            'test_c08_payload_stack_compare_to_registration',
            'test_all_c08_payload_stack_compare_to_input_evidence_is_exact',
            'test_payload_stack_compare_to_state',
            'test_reference_graph_and_actual_c08_payload_stack_compare_to',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2603']['tests'])
        for symbol_name in [
            'source_payload_stack_compare_to_state_input.item_id',
            'source_payload_stack_compare_to_state_input.other_item_id',
            'source_payload_stack_compare_to_state_result.compare_to',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_stack_compare_to_state'))
        self.assertTrue(ledger['N2603']['deferred_exprs'])

    def test_all_c08_payload_stack_compare_to_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_payload_stack_compare_to_state_input.item_id',
            'source_payload_stack_compare_to_state_input.other_item_id',
            'source_payload_stack_compare_to_state_result.compare_to',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_stack_compare_to_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2603']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_stack_compare_to_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # PayloadStack.compareTo(PayloadStack)
        # (PayloadStack.java:40-42) delegates to the
        # item's compareTo; the item is an
        # UnlockableContent and neither it nor
        # MappableContent overrides compareTo, so the
        # call is Content.compareTo. The GD function
        # therefore calls the GD Content.compareTo
        # port with the two precomputed content ids
        # and returns its result unchanged -- the
        # ordering logic lives in exactly one place.
        self.assertIn('static func source_payload_stack_compare_to_state(item_id: int, other_item_id: int) -> Dictionary:', registry_state)
        self.assertIn('return {"compare_to": source_content_compare_to_state(item_id, other_item_id)["compare_to"]}', registry_state)
        # The delegate must NOT duplicate the callee's
        # comparison logic under its own parameters.
        self.assertNotIn('{"compare_to": 1 if item_id > other_item_id', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the four N2603 functions sit
        # right after the N2601 stack toString family
        # in bundle order Content -> ItemStack ->
        # LiquidStack -> PayloadStack, before
        # source_planet_has_grid_state (N2586). This
        # delegate closes the compareTo family.
        self.assertLess(
            registry_state.index('static func source_liquid_stack_compare_to_state('),
            registry_state.index('static func source_payload_stack_compare_to_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_stack_compare_to_state('),
            registry_state.index('static func source_planet_has_grid_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): a greater content id returns 1, a
        # smaller one returns -1, equal ids return 0;
        # the result is a real int; the delegate
        # agrees with the Content.compareTo port on
        # every probed pair; negative ids follow the
        # same order; the result is a one-key
        # envelope; repeated calls agree.
        proof = COMPARE_TO_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_stack_compare_to(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadStackCompareToProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_STACK_COMPARE_TO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
