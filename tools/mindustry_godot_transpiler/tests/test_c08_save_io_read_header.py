import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIoReadHeaderProof.gd'

PROOF_KEYS = ['msav_ok', 'msav_error_empty', 'wrong_byte_not_ok', 'error_message_exact', 'negative_byte_format', 'short_bytes_not_ok', 'empty_bytes_format', 'ok_is_bool']

EXPECTED_EXPRS = ['public class SaveIO{', "    public static final byte[] header = {'M', 'S', 'A', 'V'};", '    public static void readHeader(DataInput input) throws IOException{', '        byte[] bytes = new byte[header.length];', '        input.readFully(bytes);', '        if(!Arrays.equals(bytes, header)){', '            throw new IOException("Incorrect header! Expecting: " + Arrays.toString(header) + "; Actual: " + Arrays.toString(bytes));']

INPUT_SYMBOLS = ['source_save_io_read_header_input.bytes', 'source_save_io_read_header_result.ok', 'source_save_io_read_header_result.error']


class C08SaveIoReadHeaderTests(unittest.TestCase):
    def test_c08_save_io_read_header_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.readHeader(DataInput)', ledger['N2698']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2698']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_read_header_state', ledger['N2698']['godot_owner'])
        self.assertIn('/root/C08SaveIoReadHeaderProof', ledger['N2698']['runtime_proof'])
        for name in ['test_c08_save_io_read_header_registration', 'test_all_c08_save_io_read_header_input_evidence_is_exact', 'test_save_io_read_header_state', 'test_reference_graph_and_actual_c08_save_io_read_header']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2698']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_read_header_state'))
        self.assertTrue(ledger['N2698']['deferred_exprs'])

    def test_all_c08_save_io_read_header_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_read_header_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2698']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_read_header_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_save_io_read_header_state(bytes: Array) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_save_io_get_version_state'), state_text.index('static func source_save_io_read_header_state'))
        self.assertLess(state_text.index('static func source_save_io_read_header_state'), state_text.index('static func source_save_file_reader_custom_chunk_should_write_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_read_header(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIoReadHeaderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_READ_HEADER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
