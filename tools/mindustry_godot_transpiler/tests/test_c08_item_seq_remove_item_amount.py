import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqRemoveItemAmountProof.gd'

PROOF_KEYS = ['item_seq_remove_item_amount_basic', 'item_seq_remove_item_amount_exact_removal', 'item_seq_remove_item_amount_goes_negative', 'item_seq_remove_item_amount_zero_noop', 'item_seq_remove_item_amount_negative_amount_adds', 'item_seq_remove_item_amount_other_slots_untouched', 'item_seq_remove_item_amount_input_not_mutated', 'item_seq_remove_item_amount_total_tracks']

EXPECTED_EXPRS = ['    public void remove(Item item, int amount){', '        add(item, -amount);', 'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{']

INPUT_SYMBOLS = ['source_item_seq_remove_item_amount_input.values', 'source_item_seq_remove_item_amount_input.total', 'source_item_seq_remove_item_amount_input.item_id', 'source_item_seq_remove_item_amount_input.amount', 'source_item_seq_remove_item_amount_result.values', 'source_item_seq_remove_item_amount_result.total']


class C08ItemSeqRemoveItemAmountTests(unittest.TestCase):
    def test_c08_item_seq_remove_item_amount_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ItemSeq.remove(Item, int)', ledger['N2677']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2677']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_seq_remove_item_amount_state', ledger['N2677']['godot_owner'])
        self.assertIn('/root/C08ItemSeqRemoveItemAmountProof', ledger['N2677']['runtime_proof'])
        for name in ['test_c08_item_seq_remove_item_amount_registration', 'test_all_c08_item_seq_remove_item_amount_input_evidence_is_exact', 'test_item_seq_remove_item_amount_state', 'test_reference_graph_and_actual_c08_item_seq_remove_item_amount']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2677']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_remove_item_amount_state'))
        self.assertTrue(ledger['N2677']['deferred_exprs'])

    def test_all_c08_item_seq_remove_item_amount_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_remove_item_amount_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2677']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_remove_item_amount_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_seq_remove_item_state('), state_text.index('static func source_item_seq_remove_item_amount_state('))
        self.assertLess(state_text.index('static func source_item_seq_remove_item_amount_state('), state_text.index('static func source_planet_get_start_sector_state('))
        self.assertIn('static func source_item_seq_remove_item_amount_state(values: Array, total: int, item_id: int, amount: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_remove_item_amount(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqRemoveItemAmountProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_REMOVE_ITEM_AMOUNT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
