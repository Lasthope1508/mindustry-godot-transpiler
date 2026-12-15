import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqWriteProof.gd'

PROOF_KEYS = ['payload_seq_write_negated_size', 'payload_seq_write_entry_order', 'payload_seq_write_empty', 'payload_seq_write_byte_wrap', 'payload_seq_write_short_wrap', 'payload_seq_write_int_wrap', 'payload_seq_write_size_field', 'payload_seq_write_input_unchanged']

EXPECTED_EXPRS = ['    public void write(Writes write){', '        //IMPORTANT NOTICE: size is negated here because I changed the format of this class at some point', '        //negated = new format', '        write.s(-payloads.size);', '        for(var entry : payloads.entries()){', '            write.b(entry.key.getContentType().ordinal());', '            write.s(entry.key.id);', '            write.i(entry.value);', '        }', '    }']

INPUT_SYMBOLS = ['source_payload_seq_write_state_input.entries', 'source_payload_seq_write_state_result.ops', 'source_payload_seq_write_state_result.size']


class C08PayloadSeqWriteTests(unittest.TestCase):
    def test_c08_payload_seq_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PayloadSeq.write(Writes)', ledger['N2799']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2799']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_payload_seq_write_state', ledger['N2799']['godot_owner'])
        self.assertIn('/root/C08PayloadSeqWriteProof', ledger['N2799']['runtime_proof'])
        for name in ['test_c08_payload_seq_write_registration', 'test_all_c08_payload_seq_write_input_evidence_is_exact', 'test_payload_seq_write_state', 'test_reference_graph_and_actual_c08_payload_seq_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2799']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_write_state'))
        self.assertTrue(ledger['N2799']['deferred_exprs'])

    def test_all_c08_payload_seq_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2799']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_write_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_payload_seq_write_state(entries: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_payload_seq_contains_stack_state('),
            state.index('static func source_payload_seq_write_state('),
        )
        self.assertLess(
            state.index('static func source_payload_seq_write_state('),
            state.index('static func source_payload_seq_read_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
