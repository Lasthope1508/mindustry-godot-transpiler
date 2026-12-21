import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqRemoveAmountProof.gd'

PROOF_KEYS = ['remove_amount', 'negated_op', 'zero_amount', 'negative_amount_adds', 'null_block_noop', 'absent_goes_negative', 'min_int_negation_wraps', 'input_not_mutated']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_payload_seq_remove_amount_state_input.entries', 'source_payload_seq_remove_amount_state_input.total', 'source_payload_seq_remove_amount_state_input.block', 'source_payload_seq_remove_amount_state_input.amount', 'source_payload_seq_remove_amount_state_result.entries', 'source_payload_seq_remove_amount_state_result.total', 'source_payload_seq_remove_amount_state_result.ops']


class C08PayloadSeqRemoveAmountTests(unittest.TestCase):
    def test_c08_payload_seq_remove_amount_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PayloadSeq.remove(UnlockableContent,int)', ledger['N2864']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2864']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_payload_seq_remove_amount_state', ledger['N2864']['godot_owner'])
        self.assertIn('/root/C08PayloadSeqRemoveAmountProof', ledger['N2864']['runtime_proof'])
        for name in ['test_c08_payload_seq_remove_amount_registration', 'test_all_c08_payload_seq_remove_amount_input_evidence_is_exact', 'test_payload_seq_remove_amount_state', 'test_reference_graph_and_actual_c08_payload_seq_remove_amount']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2864']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_remove_amount_state'))
        self.assertTrue(ledger['N2864']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2130' in d for d in ledger['N2864']['deferred_exprs']))

    def test_all_c08_payload_seq_remove_amount_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_remove_amount_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2864']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_remove_amount_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_payload_seq_remove_amount_state(', state)
        self.assertLess(state.index('static func source_payload_seq_remove_block_state('), state.index('static func source_payload_seq_remove_amount_state('))
        self.assertLess(state.index('static func source_payload_seq_remove_amount_state('), state.index('static func source_payload_seq_remove_seq_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_remove_amount(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqRemoveAmountProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_REMOVE_AMOUNT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
