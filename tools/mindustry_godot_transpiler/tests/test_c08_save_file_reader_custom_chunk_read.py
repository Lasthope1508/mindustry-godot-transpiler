import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderCustomChunkReadProof.gd'

PROOF_KEYS = ['delegates_read', 'length_ignored_zero', 'length_ignored_negative', 'length_ignored_huge', 'throw_propagates', 'error_text', 'ops_single', 'completed_flag']

EXPECTED_EXPRS = ['        default void read(DataInput stream, int length) throws IOException{', '            read(stream);']

INPUT_SYMBOLS = ['source_save_file_reader_custom_chunk_read_state_input.length', 'source_save_file_reader_custom_chunk_read_state_input.read_throws', 'source_save_file_reader_custom_chunk_read_state_input.error', 'source_save_file_reader_custom_chunk_read_state_result.ops', 'source_save_file_reader_custom_chunk_read_state_result.length', 'source_save_file_reader_custom_chunk_read_state_result.error', 'source_save_file_reader_custom_chunk_read_state_result.thrown', 'source_save_file_reader_custom_chunk_read_state_result.completed']


class C08SaveFileReaderCustomChunkReadTests(unittest.TestCase):
    def test_c08_save_file_reader_custom_chunk_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveFileReader.CustomChunk.read(DataInput, int)', ledger['N2797']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2797']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_file_reader_custom_chunk_read_state', ledger['N2797']['godot_owner'])
        self.assertIn('/root/C08SaveFileReaderCustomChunkReadProof', ledger['N2797']['runtime_proof'])
        for name in ['test_c08_save_file_reader_custom_chunk_read_registration', 'test_all_c08_save_file_reader_custom_chunk_read_input_evidence_is_exact', 'test_save_file_reader_custom_chunk_read_state', 'test_reference_graph_and_actual_c08_save_file_reader_custom_chunk_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2797']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_custom_chunk_read_state'))
        self.assertTrue(ledger['N2797']['deferred_exprs'])

    def test_all_c08_save_file_reader_custom_chunk_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_custom_chunk_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2797']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_custom_chunk_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_file_reader_custom_chunk_read_state(', state)
        self.assertLess(state.index('static func source_save_file_reader_read_string_map_state('), state.index('static func source_save_file_reader_custom_chunk_read_state('))
        self.assertLess(state.index('static func source_save_file_reader_custom_chunk_read_state('), state.index('static func source_save_file_reader_custom_chunk_should_write_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_custom_chunk_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderCustomChunkReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_CUSTOM_CHUNK_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
