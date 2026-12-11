import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqIteratorProof.gd'

PROOF_KEYS = ['item_seq_iterator_count', 'item_seq_iterator_first', 'item_seq_iterator_zero_skipped', 'item_seq_iterator_empty', 'item_seq_iterator_negative_kept', 'item_seq_iterator_result_keys', 'item_seq_iterator_input_not_mutated', 'item_seq_iterator_deterministic']

EXPECTED_EXPRS = ['    public Iterator<ItemStack> iterator(){', '        return toSeq().iterator();']

INPUT_SYMBOLS = ['source_item_seq_iterator_input.values', 'source_item_seq_iterator_input.item_names', 'source_item_seq_iterator_result.items', 'source_item_seq_iterator_result.count']


class C08ItemSeqIteratorTests(unittest.TestCase):
    def test_c08_item_seq_iterator_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ItemSeq.iterator()', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_seq_iterator_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08ItemSeqIteratorProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_item_seq_iterator_registration', 'test_all_c08_item_seq_iterator_input_evidence_is_exact', 'test_item_seq_iterator_state', 'test_reference_graph_and_actual_c08_item_seq_iterator']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_iterator_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_item_seq_iterator_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_iterator_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_iterator_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_seq_remove_item_amount_state('), state_text.index('static func source_item_seq_iterator_state('))
        self.assertLess(state_text.index('static func source_item_seq_iterator_state('), state_text.index('static func source_planet_get_start_sector_state('))
        self.assertIn('static func source_item_seq_iterator_state(values: Array, item_names: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_iterator(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqIteratorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_ITERATOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
