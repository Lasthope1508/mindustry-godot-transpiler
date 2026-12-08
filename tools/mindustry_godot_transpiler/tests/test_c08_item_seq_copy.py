import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
ITEM_SEQ_COPY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqCopyProof.gd'

PROOF_KEYS = [
    'copy_values_match_source',
    'copy_total_matches_source',
    'copy_is_independent_after_mutation',
    'copy_returns_one_key_envelope',
    'copy_values_is_array',
    'copy_deterministic',
    'copy_stateless_across_calls',
    'copy_result_has_copy_key',
]

EXPECTED_EXPRS = [
    '    public ItemSeq copy(){',
    '        out.total = total;',
    '        System.arraycopy(values, 0, out.values, 0, values.length);',
    'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{',
]

INPUT_SYMBOLS = [
    'source_item_seq_copy_state_input.values',
    'source_item_seq_copy_state_input.total',
    'source_item_seq_copy_state_result.copy',
]


class C08ItemSeqCopyTests(unittest.TestCase):
    def test_c08_item_seq_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ItemSeq.copy() (ItemSeq.java:30-35) is
        # the first of the four bundled methods of
        # N2623 (C8-28 SLOT-B2, Tier B -- the whole
        # ItemSeq builders bundle into one slice
        # number: same GD home, same frame; N2623
        # ports copy + toSeq + toArray +
        # has(ItemSeq)):
        #     public ItemSeq copy(){
        #         ItemSeq out = new ItemSeq();
        #         out.total = total;
        #         System.arraycopy(values, 0, out.values, 0, values.length);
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
            'ItemSeq.copy()',
            ledger['N2623']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2623']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_seq_copy_state',
            ledger['N2623']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemSeqCopyProof',
            ledger['N2623']['runtime_proof'],
        )
        for name in [
            'test_c08_item_seq_copy_registration',
            'test_all_c08_item_seq_copy_input_evidence_is_exact',
            'test_item_seq_copy_state',
            'test_reference_graph_and_actual_c08_item_seq_copy',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2623']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_copy_state'))
        self.assertTrue(ledger['N2623']['deferred_exprs'])

    def test_all_c08_item_seq_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2623']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_copy_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ItemSeq.copy() (ItemSeq.java:30-35)
        #         System.arraycopy(values, 0, out.values, 0, values.length);
        # A pure copy of the frame model: the values Array is duplicated
        # and the total carried over -- the copy is independent of the
        # source (the N2585 mutation-independence precedent).
        self.assertIn('static func source_item_seq_copy_state(values: Array, total: int) -> Dictionary:', registry_state)
        self.assertIn('return {"copy": {"values": values.duplicate(), "total": total}}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: copy (Java 30) sits before toSeq (Java 50) and
        # before the N2609 ItemSeq has family (Java 79).
        self.assertLess(
            registry_state.index('static func source_item_seq_copy_state('),
            registry_state.index('static func source_item_seq_to_seq_state('),
        )
        self.assertLess(
            registry_state.index('static func source_item_seq_copy_state('),
            registry_state.index('static func source_item_seq_has_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = ITEM_SEQ_COPY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
