import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOWriteStringsMaxLenProof.gd'

PROOF_KEYS = ['type_io_write_strings_max_len_case_a', 'type_io_write_strings_max_len_case_b', 'type_io_write_strings_max_len_case_c', 'type_io_write_strings_max_len_case_d', 'type_io_write_strings_max_len_envelope', 'type_io_write_strings_max_len_deterministic', 'type_io_write_strings_max_len_stateless', 'type_io_write_strings_max_len_case_e']

EXPECTED_EXPRS = ['    public static void writeStrings(Writes write, String[] strings, int maxLen){', '        write.b(Math.min(strings.length, maxLen));', '        for(int i = 0; i < Math.min(strings.length, maxLen); i++){', '            writeString(write, strings[i]);', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_write_strings_max_len_state_input.is_null', 'source_type_io_write_strings_max_len_state_input.strings', 'source_type_io_write_strings_max_len_state_input.max_len', 'source_type_io_write_strings_max_len_state_result.ops', 'source_type_io_write_strings_max_len_state_result.throws']


class C08TypeIoWriteStringsMaxLenTests(unittest.TestCase):
    def test_c08_type_io_write_strings_max_len_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.writeStrings(Writes, String[], int)', ledger['N2731']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2731']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_write_strings_max_len_state', ledger['N2731']['godot_owner'])
        self.assertIn('/root/C08TypeIOWriteStringsMaxLenProof', ledger['N2731']['runtime_proof'])
        for name in ['test_c08_type_io_write_strings_max_len_registration', 'test_all_c08_type_io_write_strings_max_len_input_evidence_is_exact', 'test_type_io_write_strings_max_len_state', 'test_reference_graph_and_actual_c08_type_io_write_strings_max_len']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2731']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_strings_max_len_state'))
        self.assertTrue(ledger['N2731']['deferred_exprs'])

    def test_all_c08_type_io_write_strings_max_len_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_strings_max_len_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2731']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_write_strings_max_len_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_read_trace_info_state('), state_text.index('static func source_type_io_write_strings_max_len_state('))
        self.assertLess(state_text.index('static func source_type_io_write_strings_max_len_state('), state_text.index('static func source_type_io_write_strings_state('))
        self.assertIn('static func source_type_io_write_strings_max_len_state(is_null: bool, strings: Array, max_len: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_write_strings_max_len(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOWriteStringsMaxLenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_WRITE_STRINGS_MAX_LEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
