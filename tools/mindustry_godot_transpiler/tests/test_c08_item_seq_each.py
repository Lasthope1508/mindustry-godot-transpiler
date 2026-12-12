import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqEachProof.gd'

PROOF_KEYS = ['item_seq_each_skips_zero', 'item_seq_each_index_order', 'item_seq_each_negative_visited', 'item_seq_each_empty', 'item_seq_each_all_zero', 'item_seq_each_amounts', 'item_seq_each_names', 'item_seq_each_input_untouched']

EXPECTED_EXPRS = ['    public void each(ItemConsumer cons){', '        for(int i = 0; i < values.length; i++){', '            if(values[i] != 0){', '                cons.accept(Vars.content.item(i), values[i]);']

INPUT_SYMBOLS = ['source_item_seq_each_input.values', 'source_item_seq_each_input.item_names', 'source_item_seq_each_result.visited']


class C08ItemSeqEachTests(unittest.TestCase):
    def test_c08_item_seq_each_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ItemSeq.each(ItemConsumer)', ledger['N2724']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2724']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_seq_each_state', ledger['N2724']['godot_owner'])
        self.assertIn('/root/C08ItemSeqEachProof', ledger['N2724']['runtime_proof'])
        for name in ['test_c08_item_seq_each_registration', 'test_all_c08_item_seq_each_input_evidence_is_exact', 'test_item_seq_each_state', 'test_reference_graph_and_actual_c08_item_seq_each']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2724']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_each_state'))
        self.assertTrue(ledger['N2724']['deferred_exprs'])

    def test_all_c08_item_seq_each_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_each_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2724']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_each_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_seq_copy_state('), state_text.index('static func source_item_seq_each_state('))
        self.assertLess(state_text.index('static func source_item_seq_each_state('), state_text.index('static func source_item_seq_clear_state('))
        self.assertIn('static func source_item_seq_each_state(values: Array, item_names: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_each(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqEachProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_EACH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
