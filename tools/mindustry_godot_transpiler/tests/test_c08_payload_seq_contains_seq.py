import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PAYLOAD_SEQ_CONTAINS_SEQ_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqContainsSeqProof.gd'

PROOF_KEYS = [
    'contains_seq_all_present',
    'contains_seq_missing_fails',
    'contains_seq_exact_amount_passes',
    'contains_seq_short_amount_fails',
    'contains_seq_empty_passes',
    'contains_seq_one_short_fails_all',
    'contains_seq_returns_bool',
    'contains_seq_result_has_key',
]

EXPECTED_EXPRS = [
    '    public boolean contains(Seq<PayloadStack> stacks){',
    '        return !stacks.contains(b -> get(b.item) < b.amount);',
    'public class PayloadSeq{',
]

INPUT_SYMBOLS = [
    'source_payload_seq_contains_seq_state_input.payloads',
    'source_payload_seq_contains_seq_state_input.stacks',
    'source_payload_seq_contains_seq_state_result.contains',
]


class C08PayloadSeqContainsSeqTests(unittest.TestCase):
    def test_c08_payload_seq_contains_seq_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PayloadSeq.contains(Seq) (PayloadSeq.java:70-72) is the
        # fourth of the six bundled methods of N2627 (C8-28
        # SLOT-B6, Tier B -- Sector.name +
        # Planet.getLastSector + World.getQuadBounds +
        # PayloadSeq.contains(Seq) + ModMeta.getMinMajor +
        # ModListing.toString):
        #     public boolean contains(Seq<PayloadStack> stacks){
        #         return !stacks.contains(b -> get(b.item) < b.amount);
        #     }
        # on `public class PayloadSeq` (PayloadSeq.java).
        # The N2627 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626).
        self.assertIn(
            'PayloadSeq.contains(Seq)',
            ledger['N2627']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2627']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_payload_seq_contains_seq_state',
            ledger['N2627']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PayloadSeqContainsSeqProof',
            ledger['N2627']['runtime_proof'],
        )
        for name in [
            'test_c08_payload_seq_contains_seq_registration',
            'test_all_c08_payload_seq_contains_seq_input_evidence_is_exact',
            'test_payload_seq_contains_seq_state',
            'test_reference_graph_and_actual_c08_payload_seq_contains_seq',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2627']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_contains_seq_state'))
        self.assertTrue(ledger['N2627']['deferred_exprs'])

    def test_all_c08_payload_seq_contains_seq_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_contains_seq_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2627']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_contains_seq_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # PayloadSeq.contains(Seq) (PayloadSeq.java:70-72)
        #         return !stacks.contains(b -> get(b.item) < b.amount);
        # A pure delegate into the get callee: true iff no stack
        # asks for more than is held.
        self.assertIn('static func source_payload_seq_contains_seq_state(payloads: Dictionary, stacks: Array) -> Dictionary:', registry_state)
        self.assertIn('if source_payload_seq_get_state(payloads, str(stack.get("item", "")))["amount"] < int(stack.get("amount", 0)):', registry_state)
        self.assertIn('return {"contains": false}', registry_state)
        self.assertIn('return {"contains": true}', registry_state)
        # Placement: contains(Seq) (Java 70) sits after get (Java
        # 66) and before contains(UnlockableContent, int) (Java 74)
        # in the PayloadSeq family.
        self.assertLess(
            registry_state.index('static func source_payload_seq_get_state('),
            registry_state.index('static func source_payload_seq_contains_seq_state('),
        )
        self.assertLess(
            registry_state.index('static func source_payload_seq_contains_seq_state('),
            registry_state.index('static func source_payload_seq_contains_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PAYLOAD_SEQ_CONTAINS_SEQ_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_contains_seq(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqContainsSeqProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_CONTAINS_SEQ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
