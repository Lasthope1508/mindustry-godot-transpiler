import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderWriteStringMapProof.gd'

PROOF_KEYS = ['write_short_first', 'count_value', 'key_value_order', 'visited_order', 'empty_map', 'ops_size', 'short_wrap', 'independent_calls']

EXPECTED_EXPRS = ['    public void writeStringMap(DataOutput stream, ObjectMap<String, String> map) throws IOException{', '        stream.writeShort(map.size);', '        for(Entry<String, String> entry : map.entries()){', '            stream.writeUTF(entry.key);']

INPUT_SYMBOLS = ['source_save_file_reader_write_string_map_state_input.entries', 'source_save_file_reader_write_string_map_state_result.ops', 'source_save_file_reader_write_string_map_state_result.count']


class C08SaveFileReaderWriteStringMapTests(unittest.TestCase):
    def test_c08_save_file_reader_write_string_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveFileReader.writeStringMap(DataOutput, ObjectMap<String, String>)', ledger['N2780']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2780']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_file_reader_write_string_map_state', ledger['N2780']['godot_owner'])
        self.assertIn('/root/C08SaveFileReaderWriteStringMapProof', ledger['N2780']['runtime_proof'])
        for name in ['test_c08_save_file_reader_write_string_map_registration', 'test_all_c08_save_file_reader_write_string_map_input_evidence_is_exact', 'test_save_file_reader_write_string_map_state', 'test_reference_graph_and_actual_c08_save_file_reader_write_string_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2780']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_write_string_map_state'))
        self.assertTrue(ledger['N2780']['deferred_exprs'])

    def test_all_c08_save_file_reader_write_string_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_write_string_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2780']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_write_string_map_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_file_reader_write_string_map_state(', state)
        self.assertLess(state.index('static func source_save_file_reader_skip_chunk_state('), state.index('static func source_save_file_reader_write_string_map_state('))
        self.assertLess(state.index('static func source_save_file_reader_write_string_map_state('), state.index('static func source_save_file_reader_custom_chunk_should_write_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_write_string_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderWriteStringMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_WRITE_STRING_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
