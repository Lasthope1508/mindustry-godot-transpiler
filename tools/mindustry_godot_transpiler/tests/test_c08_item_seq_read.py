import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqReadProof.gd'

PROOF_KEYS = ['isr_values_in_order', 'isr_missing_reads_zero', 'isr_total_sum', 'isr_negative_lowers_total', 'isr_unknown_key_ignored', 'isr_empty_json_all_zero', 'isr_no_error_key', 'isr_result_is_dictionary']

EXPECTED_EXPRS = ['    public void read(Json json, JsonValue jsonData){', '        total = 0;', '            values[item.id] = jsonData.getInt(item.name, 0);', '            total += values[item.id];']

INPUT_SYMBOLS = ['source_item_seq_read_state_input.item_names', 'source_item_seq_read_state_input.json_values', 'source_item_seq_read_state_result.values', 'source_item_seq_read_state_result.total']


class ItemSeqReadTests(unittest.TestCase):
    def test_c08_item_seq_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ItemSeq.read(Json,JsonValue)', ledger['N2817']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2817']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_seq_read_state', ledger['N2817']['godot_owner'])
        self.assertIn('/root/C08ItemSeqReadProof', ledger['N2817']['runtime_proof'])
        for name in ['test_c08_item_seq_read_registration', 'test_all_c08_item_seq_read_input_evidence_is_exact', 'test_item_seq_read_state', 'test_reference_graph_and_actual_c08_item_seq_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2817']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_read_state'))
        self.assertTrue(ledger['N2817']['deferred_exprs'])

    def test_all_c08_item_seq_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2817']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_seq_write_state('), state_text.index('static func source_item_seq_read_state('))
        self.assertLess(state_text.index('static func source_item_seq_read_state('), state_text.index('static func source_item_seq_iterator_state('))
        self.assertIn('static func source_item_seq_read_state(item_names: Array, json_values: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
