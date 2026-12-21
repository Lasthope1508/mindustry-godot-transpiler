import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqClearProof.gd'

PROOF_KEYS = ['clears_entries', 'total_zero', 'clear_op', 'clear_empty', 'negative_total_reset', 'stale_total_reset', 'input_not_mutated', 'multi_entry']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_payload_seq_clear_state_input.entries', 'source_payload_seq_clear_state_input.total', 'source_payload_seq_clear_state_result.entries', 'source_payload_seq_clear_state_result.total', 'source_payload_seq_clear_state_result.ops']


class C08PayloadSeqClearTests(unittest.TestCase):
    def test_c08_payload_seq_clear_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PayloadSeq.clear()', ledger['N2864']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2864']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_payload_seq_clear_state', ledger['N2864']['godot_owner'])
        self.assertIn('/root/C08PayloadSeqClearProof', ledger['N2864']['runtime_proof'])
        for name in ['test_c08_payload_seq_clear_registration', 'test_all_c08_payload_seq_clear_input_evidence_is_exact', 'test_payload_seq_clear_state', 'test_reference_graph_and_actual_c08_payload_seq_clear']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2864']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_clear_state'))
        self.assertTrue(ledger['N2864']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2130' in d for d in ledger['N2864']['deferred_exprs']))

    def test_all_c08_payload_seq_clear_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_clear_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2864']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_clear_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_payload_seq_clear_state(', state)
        self.assertLess(state.index('static func source_payload_seq_remove_all_state('), state.index('static func source_payload_seq_clear_state('))
        self.assertLess(state.index('static func source_payload_seq_clear_state('), state.index('static func source_payload_seq_get_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_clear(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqClearProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_CLEAR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
