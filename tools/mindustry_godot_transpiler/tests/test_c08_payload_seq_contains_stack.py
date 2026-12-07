import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PAYLOAD_SEQ_CONTAINS_STACK_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqContainsStackProof.gd'

PROOF_KEYS = [
    'contains_stack_held_enough_true',
    'contains_stack_held_short_false',
    'contains_stack_absent_false',
    'contains_stack_missing_amount_zero',
    'contains_stack_returns_one_key_envelope',
    'contains_stack_returns_bool_not_int',
    'contains_stack_deterministic',
    'contains_stack_result_has_contains_key',
]

EXPECTED_EXPRS = [
    '    public boolean contains(PayloadStack stack){',
    '        return get(stack.item) >= stack.amount;',
    'public class PayloadSeq{',
]

INPUT_SYMBOLS = [
    'source_payload_seq_contains_stack_state_input.payloads',
    'source_payload_seq_contains_stack_state_input.stack',
    'source_payload_seq_contains_stack_state_result.contains',
]


class C08PayloadSeqContainsStackTests(unittest.TestCase):
    def test_c08_payload_seq_contains_stack_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PayloadSeq.contains(PayloadStack) (PayloadSeq.java:82-84) is
        # the sixth of the nine bundled methods of
        # N2609 (C8-26 SLOT-A4, Tier A -- the whole
        # PayloadSeq/ItemSeq reads bundle into
        # one slice number: same GD home, same frame;
        # N2609 ports isEmpty + any + get +
        # contains(UnlockableContent, int) +
        # contains(UnlockableContent) +
        # contains(PayloadStack) + has(Item) +
        # has(Item, int) + get(Item)):
        #     public boolean contains(PayloadStack stack){
        #         return get(stack.item) >= stack.amount;
        # on `public class PayloadSeq` (PayloadSeq.java).
        # The N2609 ledger entry is shared by all nine bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608).
        self.assertIn(
            'PayloadSeq.contains(PayloadStack)',
            ledger['N2609']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2609']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_payload_seq_contains_stack_state',
            ledger['N2609']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PayloadSeqContainsStackProof',
            ledger['N2609']['runtime_proof'],
        )
        for name in [
            'test_c08_payload_seq_contains_stack_registration',
            'test_all_c08_payload_seq_contains_stack_input_evidence_is_exact',
            'test_payload_seq_contains_stack_state',
            'test_reference_graph_and_actual_c08_payload_seq_contains_stack',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2609']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_contains_stack_state'))
        self.assertTrue(ledger['N2609']['deferred_exprs'])

    def test_all_c08_payload_seq_contains_stack_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_contains_stack_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2609']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_contains_stack_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # PayloadSeq.contains(PayloadStack) (PayloadSeq.java:82-84)
        #         return get(stack.item) >= stack.amount;
        # A pure delegate into the get callee (A4.3) with the stack item and amount unpacked from the stack Dictionary (the N2585 stack model).
        self.assertIn('static func source_payload_seq_contains_stack_state(payloads: Dictionary, stack: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return {"contains": source_payload_seq_get_state(payloads, str(stack.get("item", "")))["amount"] >= int(stack.get("amount", 0))}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: contains(PayloadStack) (Java 82) sits after contains(UnlockableContent) (Java 78) and before the ItemSeq family.
        self.assertLess(
            registry_state.index('static func source_payload_seq_contains_block_state('),
            registry_state.index('static func source_payload_seq_contains_stack_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_seq_contains_stack_state('),
            registry_state.index('static func source_item_seq_has_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PAYLOAD_SEQ_CONTAINS_STACK_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_contains_stack(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqContainsStackProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_CONTAINS_STACK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
