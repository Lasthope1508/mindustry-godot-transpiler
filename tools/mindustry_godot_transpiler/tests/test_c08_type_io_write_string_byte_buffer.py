import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOWriteStringByteBufferProof.gd'

PROOF_KEYS = ['type_io_write_string_byte_buffer_case_a', 'type_io_write_string_byte_buffer_case_b', 'type_io_write_string_byte_buffer_case_c', 'type_io_write_string_byte_buffer_case_d', 'type_io_write_string_byte_buffer_envelope', 'type_io_write_string_byte_buffer_deterministic', 'type_io_write_string_byte_buffer_stateless', 'type_io_write_string_byte_buffer_case_e']

EXPECTED_EXPRS = ['    public static void writeString(ByteBuffer write, String string){', '        if(string != null){', '            byte[] bytes = string.getBytes(charset);', '            write.putShort((short)bytes.length);', '            write.put(bytes);', '            write.putShort((short)-1);', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_write_string_byte_buffer_state_input.is_null', 'source_type_io_write_string_byte_buffer_state_input.text', 'source_type_io_write_string_byte_buffer_state_result.ops']


class C08TypeIOWriteStringByteBufferTests(unittest.TestCase):
    def test_c08_type_io_write_string_byte_buffer_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.writeString(ByteBuffer, String)', ledger['N2712']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2712']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_write_string_byte_buffer_state', ledger['N2712']['godot_owner'])
        self.assertIn('/root/C08TypeIOWriteStringByteBufferProof', ledger['N2712']['runtime_proof'])
        for name in ['test_c08_type_io_write_string_byte_buffer_registration', 'test_all_c08_type_io_write_string_byte_buffer_input_evidence_is_exact', 'test_type_io_write_string_byte_buffer_state', 'test_reference_graph_and_actual_c08_type_io_write_string_byte_buffer']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2712']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_string_byte_buffer_state'))
        self.assertTrue(ledger['N2712']['deferred_exprs'])

    def test_all_c08_type_io_write_string_byte_buffer_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_string_byte_buffer_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2712']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_write_string_byte_buffer_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_read_string_state('), state_text.index('static func source_type_io_write_string_byte_buffer_state('))
        self.assertLess(state_text.index('static func source_type_io_write_string_byte_buffer_state('), state_text.index('static func source_type_io_read_string_byte_buffer_state('))
        self.assertIn('static func source_type_io_write_string_byte_buffer_state(is_null: bool, text: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_write_string_byte_buffer(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOWriteStringByteBufferProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_WRITE_STRING_BYTE_BUFFER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
