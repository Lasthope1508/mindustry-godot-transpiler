import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PAYLOAD_SEQ_CONTAINS_BLOCK_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqContainsBlockProof.gd'

PROOF_KEYS = [
    'contains_block_present_true',
    'contains_block_absent_false',
    'contains_block_zero_amount_false',
    'contains_block_returns_one_key_envelope',
    'contains_block_returns_bool_not_int',
    'contains_block_deterministic',
    'contains_block_stateless_across_calls',
    'contains_block_result_has_contains_key',
]

EXPECTED_EXPRS = [
    '    public boolean contains(UnlockableContent block){',
    '        return get(block) >= 1;',
    'public class PayloadSeq{',
]

INPUT_SYMBOLS = [
    'source_payload_seq_contains_block_state_input.payloads',
    'source_payload_seq_contains_block_state_input.block_name',
    'source_payload_seq_contains_block_state_result.contains',
]


class C08PayloadSeqContainsBlockTests(unittest.TestCase):
    def test_c08_payload_seq_contains_block_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PayloadSeq.contains(UnlockableContent) (PayloadSeq.java:78-80) is
        # the fifth of the nine bundled methods of
        # N2609 (C8-26 SLOT-A4, Tier A -- the whole
        # PayloadSeq/ItemSeq reads bundle into
        # one slice number: same GD home, same frame;
        # N2609 ports isEmpty + any + get +
        # contains(UnlockableContent, int) +
        # contains(UnlockableContent) +
        # contains(PayloadStack) + has(Item) +
        # has(Item, int) + get(Item)):
        #     public boolean contains(UnlockableContent block){
        #         return get(block) >= 1;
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
            'PayloadSeq.contains(UnlockableContent)',
            ledger['N2609']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2609']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_payload_seq_contains_block_state',
            ledger['N2609']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PayloadSeqContainsBlockProof',
            ledger['N2609']['runtime_proof'],
        )
        for name in [
            'test_c08_payload_seq_contains_block_registration',
            'test_all_c08_payload_seq_contains_block_input_evidence_is_exact',
            'test_payload_seq_contains_block_state',
            'test_reference_graph_and_actual_c08_payload_seq_contains_block',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2609']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_contains_block_state'))
        self.assertTrue(ledger['N2609']['deferred_exprs'])

    def test_all_c08_payload_seq_contains_block_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_contains_block_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2609']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_contains_block_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # PayloadSeq.contains(UnlockableContent) (PayloadSeq.java:78-80)
        #         return get(block) >= 1;
        # A pure delegate into the get callee (A4.3) with the threshold fixed at 1.
        self.assertIn('static func source_payload_seq_contains_block_state(payloads: Dictionary, block_name: String) -> Dictionary:', registry_state)
        self.assertIn('return {"contains": source_payload_seq_get_state(payloads, block_name)["amount"] >= 1}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: contains(UnlockableContent) (Java 78) sits after contains(UnlockableContent, int) (Java 74) and before contains(PayloadStack) (Java 82) in the PayloadSeq family.
        self.assertLess(
            registry_state.index('static func source_payload_seq_contains_state('),
            registry_state.index('static func source_payload_seq_contains_block_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_seq_contains_block_state('),
            registry_state.index('static func source_payload_seq_contains_stack_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PAYLOAD_SEQ_CONTAINS_BLOCK_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_contains_block(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqContainsBlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_CONTAINS_BLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
