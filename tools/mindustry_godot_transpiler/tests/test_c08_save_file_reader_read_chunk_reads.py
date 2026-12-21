import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderReadChunkReadsProof.gd'

PROOF_KEYS = ['happy_length', 'happy_ops_order', 'happy_not_thrown', 'runner_throw_error', 'runner_throw_thrown', 'throw_ops_order', 'negative_length', 'int_wrap']

EXPECTED_EXPRS = ['    public int readChunkReads(DataInput input, IORunnerLength<Reads> runner) throws IOException{', '        return readChunk(input, (in, length) -> {', '            chunkReads.input = in;', '            runner.accept(chunkReads, length);']

INPUT_SYMBOLS = ['source_save_file_reader_read_chunk_reads_state_input.length', 'source_save_file_reader_read_chunk_reads_state_input.runner_throws', 'source_save_file_reader_read_chunk_reads_state_input.error', 'source_save_file_reader_read_chunk_reads_state_result.ops', 'source_save_file_reader_read_chunk_reads_state_result.length', 'source_save_file_reader_read_chunk_reads_state_result.error', 'source_save_file_reader_read_chunk_reads_state_result.thrown']


class C08SaveFileReaderReadChunkReadsTests(unittest.TestCase):
    def test_c08_save_file_reader_read_chunk_reads_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveFileReader.readChunkReads(DataInput,IORunnerLength<Reads>)', ledger['N2870']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2870']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_file_reader_read_chunk_reads_state', ledger['N2870']['godot_owner'])
        self.assertIn('/root/C08SaveFileReaderReadChunkReadsProof', ledger['N2870']['runtime_proof'])
        for name in ['test_c08_save_file_reader_read_chunk_reads_registration', 'test_all_c08_save_file_reader_read_chunk_reads_input_evidence_is_exact', 'test_save_file_reader_read_chunk_reads_state', 'test_reference_graph_and_actual_c08_save_file_reader_read_chunk_reads']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2870']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_read_chunk_reads_state'))
        self.assertTrue(ledger['N2870']['deferred_exprs'])

    def test_all_c08_save_file_reader_read_chunk_reads_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_read_chunk_reads_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2870']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_read_chunk_reads_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save_file_reader_read_chunk_state('), state_text.index('static func source_save_file_reader_read_chunk_reads_state('))
        self.assertLess(state_text.index('static func source_save_file_reader_read_chunk_reads_state('), state_text.index('static func source_save_file_reader_skip_chunk_state('))
        self.assertIn('static func source_save_file_reader_read_chunk_reads_state(length: int, runner_throws: bool, error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_read_chunk_reads(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderReadChunkReadsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_READ_CHUNK_READS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
