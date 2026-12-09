import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
ITEM_SEQ_TO_ARRAY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqToArrayProof.gd'

PROOF_KEYS = [
    'to_array_skips_zero_amounts',
    'to_array_keeps_nonzero_in_order',
    'to_array_stack_has_item_and_amount',
    'to_array_empty_when_all_zero',
    'to_array_returns_one_key_envelope',
    'to_array_amounts_are_ints',
    'to_array_deterministic',
    'to_array_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public ItemStack[] toArray(){',
    '                result[index ++] = new ItemStack(Vars.content.item(i), values[i]);',
    'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{',
]

INPUT_SYMBOLS = [
    'source_item_seq_to_array_state_input.values',
    'source_item_seq_to_array_state_input.item_names',
    'source_item_seq_to_array_state_result.array',
]


class C08ItemSeqToArrayTests(unittest.TestCase):
    def test_c08_item_seq_to_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemSeq.toArray() (ItemSeq.java:58-71) is
        # the third of the four bundled methods of
        # N2623 (C8-28 SLOT-B2, Tier B -- the whole
        # ItemSeq builders bundle into one slice
        # number: same GD home, same frame; N2623
        # ports copy + toSeq + toArray +
        # has(ItemSeq)):
        #     public ItemStack[] toArray(){
        #         int count = 0;
        #         for(int value : values){
        #             if(value != 0) count++;
        #         }
        #         ItemStack[] result = new ItemStack[count];
        #         int index = 0;
        #         for(int i = 0; i < values.length; i++){
        #             if(values[i] != 0){
        #                 result[index ++] = new ItemStack(Vars.content.item(i), values[i]);
        #             }
        #         }
        #         return result;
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
            'ItemSeq.toArray()',
            ledger['N2623']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2623']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_seq_to_array_state',
            ledger['N2623']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemSeqToArrayProof',
            ledger['N2623']['runtime_proof'],
        )
        for name in [
            'test_c08_item_seq_to_array_registration',
            'test_all_c08_item_seq_to_array_input_evidence_is_exact',
            'test_item_seq_to_array_state',
            'test_reference_graph_and_actual_c08_item_seq_to_array',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2623']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_to_array_state'))
        self.assertTrue(ledger['N2623']['deferred_exprs'])

    def test_all_c08_item_seq_to_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_to_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2623']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_to_array_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemSeq.toArray() (ItemSeq.java:58-71)
        #                 result[index ++] = new ItemStack(Vars.content.item(i), values[i]);
        # A pure filter of the frame model: the same shape as toSeq
        # (the GD frame does not distinguish Seq from a plain array),
        # under the "array" key -- a separate Java method, so a
        # separate register script and GD function.
        self.assertIn('static func source_item_seq_to_array_state(values: Array, item_names: Array) -> Dictionary:', registry_state)
        self.assertIn('array.append({"item": item_names[i], "amount": values[i]})', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: toArray (Java 58) sits after toSeq (Java 50) and
        # before the N2609 ItemSeq has family (Java 79).
        self.assertLess(
            registry_state.index('static func source_item_seq_to_seq_state('),
            registry_state.index('static func source_item_seq_to_array_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_seq_to_array_state('),
            registry_state.index('static func source_item_seq_has_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = ITEM_SEQ_TO_ARRAY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_to_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqToArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_TO_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
