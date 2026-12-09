import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
C08PayloadStackWithProof_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadStackWithProof.gd'

PROOF_KEYS = [
    'with_builds_stacks',
    'with_single_pair',
    'with_empty_pairs',
    'with_preserves_order',
    'with_amounts_are_int',
    'with_truncates_float_amounts',
    'with_returns_one_key_envelope',
    'with_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static PayloadStack[] with(Object... items){',
    '            stacks[i / 2] = new PayloadStack((UnlockableContent)items[i], ((Number)items[i + 1]).intValue());',
    'public class PayloadStack implements Comparable<PayloadStack>{',
]


class C08PayloadStackWithTests(unittest.TestCase):
    def test_c08_payload_stack_with_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PayloadStack.with(Object...)
        # (PayloadStack.java:23-29) is one of the six bundled
        # methods of N2625 (C8-28 SLOT-B4, Tier B):
        #    public static PayloadStack[] with(Object... items){
        #         var stacks = new PayloadStack[items.length / 2];
        #         for(int i = 0; i < items.length; i += 2){
        #             stacks[i / 2] = new PayloadStack((UnlockableContent)items[i], ((Number)items[i + 1]).intValue());
        #         }
        #         return stacks;
        #     }
        # The varargs arrive precomputed as a flat Array [name, amount, ...] and come out as an Array of fresh stack Dictionaries {"item": <name>, "amount": <int>} (the N2457/N2498 Dictionary model: the item is an UnlockableContent name). The N2625 ledger entry is shared
        # by all six bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'PayloadStack.with(Object...)',
            ledger['N2625']['java_method'],
        )
        self.assertIn(
            'source_payload_stack_with_state_input.pairs',
            ledger['N2625']['source_symbols'],
        )
        self.assertIn(
            'source_payload_stack_with_state_result.stacks',
            ledger['N2625']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_payload_stack_with_state',
            ledger['N2625']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PayloadStackWithProof',
            ledger['N2625']['runtime_proof'],
        )
        for name in [
            'test_c08_payload_stack_with_registration',
            'test_all_c08_payload_stack_with_input_evidence_is_exact',
            'test_payload_stack_with_state',
            'test_reference_graph_and_actual_c08_payload_stack_with',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2625']['tests'])
        for symbol_name in [
            'source_payload_stack_with_state_input.pairs',
            'source_payload_stack_with_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_stack_with_state'))
        self.assertTrue(ledger['N2625']['deferred_exprs'])

    def test_all_c08_payload_stack_with_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_payload_stack_with_state_input.pairs',
            'source_payload_stack_with_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_stack_with_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2625']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_stack_with_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # PayloadStack.with(Object...)
        # (PayloadStack.java:23-29): The varargs arrive precomputed as a flat Array [name, amount, ...] and come out as an Array of fresh stack Dictionaries {"item": <name>, "amount": <int>} (the N2457/N2498 Dictionary model: the item is an UnlockableContent name). This slice ports
        # ONLY this method among the stack helpers.
        self.assertIn('static func source_payload_stack_with_state(pairs: Array) -> Dictionary:', registry_state)
        self.assertIn('return {"stacks": stacks}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: with (Java 23-29) sits right before source_payload_stack_to_string_state (Java 50-55) in Java order, after source_liquid_stack_to_string_state and before source_payload_stack_list_state (Java 31-37).
        self.assertLess(
            registry_state.index('static func source_liquid_stack_to_string_state('),
            registry_state.index('static func source_payload_stack_with_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_stack_with_state('),
            registry_state.index('static func source_payload_stack_list_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_stack_with_state('),
            registry_state.index('static func source_payload_stack_to_string_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the proof keys below pin every
        # branch.
        proof = C08PayloadStackWithProof_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_stack_with(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadStackWithProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_STACK_WITH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
