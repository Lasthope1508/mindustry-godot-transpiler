import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
ITEM_SEQ_HAS_SEQ_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqHasSeqProof.gd'

PROOF_KEYS = [
    'has_seq_true_when_all_covered',
    'has_seq_false_when_one_exceeds',
    'has_seq_true_when_exact_amounts',
    'has_seq_true_when_other_empty',
    'has_seq_returns_one_key_envelope',
    'has_seq_result_is_bool',
    'has_seq_deterministic',
    'has_seq_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public boolean has(ItemSeq seq){',
    '            if(seq.values[i] > values[i]){',
    '                return false;',
    'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{',
]

INPUT_SYMBOLS = [
    'source_item_seq_has_seq_state_input.values',
    'source_item_seq_has_seq_state_input.other_values',
    'source_item_seq_has_seq_state_result.has',
]


class C08ItemSeqHasSeqTests(unittest.TestCase):
    def test_c08_item_seq_has_seq_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemSeq.has(ItemSeq) (ItemSeq.java:83-90) is
        # the fourth of the four bundled methods of
        # N2623 (C8-28 SLOT-B2, Tier B -- the whole
        # ItemSeq builders bundle into one slice
        # number: same GD home, same frame; N2623
        # ports copy + toSeq + toArray +
        # has(ItemSeq)):
        #     public boolean has(ItemSeq seq){
        #         for(int i = 0; i < values.length; i++){
        #             if(seq.values[i] > values[i]){
        #                 return false;
        #             }
        #         }
        #         return true;
        #     }
        # on `public class ItemSeq` (ItemSeq.java).
        # The N2623 ledger entry is shared by all four bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2609).
        self.assertIn(
            'ItemSeq.has(ItemSeq)',
            ledger['N2623']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2623']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_seq_has_seq_state',
            ledger['N2623']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemSeqHasSeqProof',
            ledger['N2623']['runtime_proof'],
        )
        for name in [
            'test_c08_item_seq_has_seq_registration',
            'test_all_c08_item_seq_has_seq_input_evidence_is_exact',
            'test_item_seq_has_seq_state',
            'test_reference_graph_and_actual_c08_item_seq_has_seq',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2623']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_has_seq_state'))
        self.assertTrue(ledger['N2623']['deferred_exprs'])

    def test_all_c08_item_seq_has_seq_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_has_seq_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2623']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_has_seq_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemSeq.has(ItemSeq) (ItemSeq.java:83-90)
        #             if(seq.values[i] > values[i]){
        #                 return false;
        #             }
        # A pure Array comparison: every requested amount must be
        # covered by the held amount -- one excess fails the whole
        # check (the frame assumes both arrays are sized by the
        # number of items, as Java sizes both by Vars.content.items()).
        self.assertIn('static func source_item_seq_has_seq_state(values: Array, other_values: Array) -> Dictionary:', registry_state)
        self.assertIn('if other_values[i] > values[i]:', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: has(ItemSeq) (Java 83) sits after has(Item)
        # (Java 79) and before has(Item, int) (Java 92).
        self.assertLess(
            registry_state.index('static func source_item_seq_has_state('),
            registry_state.index('static func source_item_seq_has_seq_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_seq_has_seq_state('),
            registry_state.index('static func source_item_seq_has_amount_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = ITEM_SEQ_HAS_SEQ_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_has_seq(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqHasSeqProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_HAS_SEQ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
