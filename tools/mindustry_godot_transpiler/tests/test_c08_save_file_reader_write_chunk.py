import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderWriteChunkProof.gd'

PROOF_KEYS = ['outer_buffer', 'outer_writes', 'nested_buffer', 'nested_writes', 'write_int_length', 'write_bytes_range', 'finally_restores', 'throw_skips_write_and_restores']

EXPECTED_EXPRS = ['    public void writeChunk(DataOutput output, IORunner<Writes> runner) throws IOException{', '        boolean wasNested = chunkNested;', '        chunkNested = true;', '        ReusableByteOutStream dout = wasNested ? byteOutput2 : byteOutput;', '            dout.reset();', '            runner.accept(wasNested ? writes2 : writes1);', '            int length = dout.size();', '            output.writeInt(length);', '            output.write(dout.getBytes(), 0, length);', '            chunkNested = wasNested;']

INPUT_SYMBOLS = ['source_save_file_reader_write_chunk_state_input.was_nested', 'source_save_file_reader_write_chunk_state_input.runner_throws', 'source_save_file_reader_write_chunk_state_input.error', 'source_save_file_reader_write_chunk_state_input.length', 'source_save_file_reader_write_chunk_state_result.ops', 'source_save_file_reader_write_chunk_state_result.buffer', 'source_save_file_reader_write_chunk_state_result.writes', 'source_save_file_reader_write_chunk_state_result.length', 'source_save_file_reader_write_chunk_state_result.chunk_nested', 'source_save_file_reader_write_chunk_state_result.error', 'source_save_file_reader_write_chunk_state_result.thrown']


class C08SaveFileReaderWriteChunkTests(unittest.TestCase):
    def test_c08_save_file_reader_write_chunk_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveFileReader.writeChunk(DataOutput, IORunner<Writes>)', ledger['N2780']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2780']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_file_reader_write_chunk_state', ledger['N2780']['godot_owner'])
        self.assertIn('/root/C08SaveFileReaderWriteChunkProof', ledger['N2780']['runtime_proof'])
        for name in ['test_c08_save_file_reader_write_chunk_registration', 'test_all_c08_save_file_reader_write_chunk_input_evidence_is_exact', 'test_save_file_reader_write_chunk_state', 'test_reference_graph_and_actual_c08_save_file_reader_write_chunk']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2780']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_write_chunk_state'))
        self.assertTrue(ledger['N2780']['deferred_exprs'])

    def test_all_c08_save_file_reader_write_chunk_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_write_chunk_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2780']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_write_chunk_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_file_reader_write_chunk_state(', state)
        self.assertLess(state.index('static func source_save_file_reader_write_region_state('), state.index('static func source_save_file_reader_write_chunk_state('))
        self.assertLess(state.index('static func source_save_file_reader_write_chunk_state('), state.index('static func source_save_file_reader_read_chunk_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_write_chunk(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderWriteChunkProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_WRITE_CHUNK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
