import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqCheckNegativeProof.gd'

PROOF_KEYS = ['item_seq_check_negative_basic_clamp', 'item_seq_check_negative_multiple_negatives', 'item_seq_check_negative_positives_untouched', 'item_seq_check_negative_zero_untouched', 'item_seq_check_negative_total_not_adjusted', 'item_seq_check_negative_all_negative', 'item_seq_check_negative_input_not_mutated', 'item_seq_check_negative_result_independent']

EXPECTED_EXPRS = ['    public void checkNegative(){', '        for(int i = 0; i < values.length; i++){', '            if(values[i] < 0) values[i] = 0;', 'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{']

INPUT_SYMBOLS = ['source_item_seq_check_negative_input.values', 'source_item_seq_check_negative_input.total', 'source_item_seq_check_negative_result.values', 'source_item_seq_check_negative_result.total']


class C08ItemSeqCheckNegativeTests(unittest.TestCase):
    def test_c08_item_seq_check_negative_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ItemSeq.checkNegative()', ledger['N2677']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2677']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_seq_check_negative_state', ledger['N2677']['godot_owner'])
        self.assertIn('/root/C08ItemSeqCheckNegativeProof', ledger['N2677']['runtime_proof'])
        for name in ['test_c08_item_seq_check_negative_registration', 'test_all_c08_item_seq_check_negative_input_evidence_is_exact', 'test_item_seq_check_negative_state', 'test_reference_graph_and_actual_c08_item_seq_check_negative']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2677']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_check_negative_state'))
        self.assertTrue(ledger['N2677']['deferred_exprs'])

    def test_all_c08_item_seq_check_negative_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_check_negative_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2677']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_check_negative_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_seq_check_negative_state('), state_text.index('static func source_item_seq_copy_state('))
        self.assertIn('static func source_item_seq_check_negative_state(values: Array, total: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_check_negative(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqCheckNegativeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_CHECK_NEGATIVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
