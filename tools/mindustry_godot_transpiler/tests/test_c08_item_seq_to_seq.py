import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
ITEM_SEQ_TO_SEQ_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqToSeqProof.gd'

PROOF_KEYS = [
    'to_seq_skips_zero_amounts',
    'to_seq_keeps_nonzero_in_order',
    'to_seq_stack_has_item_and_amount',
    'to_seq_empty_when_all_zero',
    'to_seq_returns_one_key_envelope',
    'to_seq_amounts_are_ints',
    'to_seq_deterministic',
    'to_seq_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public Seq<ItemStack> toSeq(){',
    '        if(values[i] != 0) out.add(new ItemStack(Vars.content.item(i), values[i]));',
    'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{',
]

INPUT_SYMBOLS = [
    'source_item_seq_to_seq_state_input.values',
    'source_item_seq_to_seq_state_input.item_names',
    'source_item_seq_to_seq_state_result.seq',
]


class C08ItemSeqToSeqTests(unittest.TestCase):
    def test_c08_item_seq_to_seq_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemSeq.toSeq() (ItemSeq.java:50-56) is
        # the second of the four bundled methods of
        # N2623 (C8-28 SLOT-B2, Tier B -- the whole
        # ItemSeq builders bundle into one slice
        # number: same GD home, same frame; N2623
        # ports copy + toSeq + toArray +
        # has(ItemSeq)):
        #     public Seq<ItemStack> toSeq(){
        #         Seq<ItemStack> out = new Seq<>();
        #         for(int i = 0; i < values.length; i++){
        #             if(values[i] != 0) out.add(new ItemStack(Vars.content.item(i), values[i]));
        #         }
        #         return out;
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
            'ItemSeq.toSeq()',
            ledger['N2623']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2623']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_seq_to_seq_state',
            ledger['N2623']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemSeqToSeqProof',
            ledger['N2623']['runtime_proof'],
        )
        for name in [
            'test_c08_item_seq_to_seq_registration',
            'test_all_c08_item_seq_to_seq_input_evidence_is_exact',
            'test_item_seq_to_seq_state',
            'test_reference_graph_and_actual_c08_item_seq_to_seq',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2623']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_to_seq_state'))
        self.assertTrue(ledger['N2623']['deferred_exprs'])

    def test_all_c08_item_seq_to_seq_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_to_seq_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2623']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_to_seq_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemSeq.toSeq() (ItemSeq.java:50-56)
        #         if(values[i] != 0) out.add(new ItemStack(Vars.content.item(i), values[i]));
        # A pure filter of the frame model: only items with a nonzero
        # amount become ItemStack Dictionaries (the N2585 stack model:
        # item name + amount int), in id order.
        self.assertIn('static func source_item_seq_to_seq_state(values: Array, item_names: Array) -> Dictionary:', registry_state)
        self.assertIn('seq.append({"item": item_names[i], "amount": values[i]})', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: toSeq (Java 50) sits after copy (Java 30) and
        # before toArray (Java 58).
        self.assertLess(
            registry_state.index('static func source_item_seq_copy_state('),
            registry_state.index('static func source_item_seq_to_seq_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_seq_to_seq_state('),
            registry_state.index('static func source_item_seq_to_array_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = ITEM_SEQ_TO_SEQ_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_to_seq(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqToSeqProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_TO_SEQ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
