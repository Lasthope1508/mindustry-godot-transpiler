import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemSeqToStringProof.gd'

PROOF_KEYS = ['result_pretty', 'ops_order', 'empty_seq', 'empty_texts', 'write_text_carried', 'result_not_write_text', 'identical_texts', 'write_leg_first']

EXPECTED_EXPRS = ['        return JsonIO.print(JsonIO.write(this));']

INPUT_SYMBOLS = ['source_item_seq_to_string_state_input.write_text', 'source_item_seq_to_string_state_input.pretty_text', 'source_item_seq_to_string_state_result.ops', 'source_item_seq_to_string_state_result.result']


class C08ItemSeqToStringTests(unittest.TestCase):
    def test_c08_item_seq_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ItemSeq.toString()', ledger['N2864']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2864']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_seq_to_string_state', ledger['N2864']['godot_owner'])
        self.assertIn('/root/C08ItemSeqToStringProof', ledger['N2864']['runtime_proof'])
        for name in ['test_c08_item_seq_to_string_registration', 'test_all_c08_item_seq_to_string_input_evidence_is_exact', 'test_item_seq_to_string_state', 'test_reference_graph_and_actual_c08_item_seq_to_string']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2864']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_to_string_state'))
        self.assertTrue(ledger['N2864']['deferred_exprs'])

    def test_all_c08_item_seq_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_seq_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/ItemSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2864']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_seq_to_string_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_item_seq_to_string_state(', state)
        self.assertLess(state.index('static func source_item_seq_read_state('), state.index('static func source_item_seq_to_string_state('))
        self.assertLess(state.index('static func source_item_seq_to_string_state('), state.index('static func source_item_seq_iterator_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_seq_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemSeqToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_SEQ_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
