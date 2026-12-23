import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIoWriteStringMaxlenProof.gd'

PROOF_KEYS = ['basic_length_prefix', 'truncation_at_maxlen', 'utf8_truncation_mid_char', 'length_byte_wraps_over_127', 'maxlen_zero_and_empty', 'exact_maxlen_not_truncated', 'null_throws_npe', 'negative_maxlen_throws']

EXPECTED_EXPRS = ['    private static void writeString(ByteBuffer buffer, String string, int maxlen){', '        //todo truncating this way may lead to wierd encoding errors at the ends of strings...', '        if(bytes.length > maxlen){', '            bytes = Arrays.copyOfRange(bytes, 0, maxlen);', '        buffer.put((byte)bytes.length);', '        buffer.put(bytes);']

INPUT_SYMBOLS = ['source_network_io_write_string_maxlen_state_input.string', 'source_network_io_write_string_maxlen_state_input.maxlen', 'source_network_io_write_string_maxlen_state_result.bytes', 'source_network_io_write_string_maxlen_state_result.length', 'source_network_io_write_string_maxlen_state_result.length_byte', 'source_network_io_write_string_maxlen_state_result.truncated', 'source_network_io_write_string_maxlen_state_result.error']


class C08NetworkIoWriteStringMaxlenTests(unittest.TestCase):
    def test_c08_network_io_write_string_maxlen_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.writeString(ByteBuffer,String,int)', ledger['N2903']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2903']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_write_string_maxlen_state', ledger['N2903']['godot_owner'])
        self.assertIn('/root/C08NetworkIoWriteStringMaxlenProof', ledger['N2903']['runtime_proof'])
        for name in ['test_c08_network_io_write_string_maxlen_registration', 'test_all_c08_network_io_write_string_maxlen_input_evidence_is_exact', 'test_network_io_write_string_maxlen_state', 'test_reference_graph_and_actual_c08_network_io_write_string_maxlen']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2903']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_write_string_maxlen_state'))
        self.assertTrue(ledger['N2903']['deferred_exprs'])
        self.assertTrue(any('owned' in d for d in ledger['N2903']['deferred_exprs']))

    def test_all_c08_network_io_write_string_maxlen_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_write_string_maxlen_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2903']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_write_string_maxlen_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_write_string_maxlen_state(', state)
        self.assertLess(state.index('static func source_network_io_read_server_data_state('), state.index('static func source_network_io_write_string_maxlen_state('))
        self.assertLess(state.index('static func source_network_io_write_string_maxlen_state('), state.index('static func source_network_io_write_string_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_write_string_maxlen(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIoWriteStringMaxlenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_WRITE_STRING_MAXLEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
