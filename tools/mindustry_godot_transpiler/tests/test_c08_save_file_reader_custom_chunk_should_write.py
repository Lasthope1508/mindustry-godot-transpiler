import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCESAVEIOSTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
C08SAVEFILEREADERCUSTOMCHUNKSHOULDWRITEPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderCustomChunkShouldWriteProof.gd'

PROOF_KEYS = [
    "should_write_returns_true",
    "should_write_result_is_bool",
    "should_write_is_bool_not_int",
    "should_write_returns_one_key_envelope",
    "should_write_result_has_should_write_key",
    "should_write_deterministic",
    "should_write_stateless_across_calls",
    "should_write_not_null",
]

EXPECTED_EXPRS = [
    "        default boolean shouldWrite(){",
    "            return true;",
    "    public interface CustomChunk{",
]

INPUT_SYMBOLS = [
    "source_save_file_reader_custom_chunk_should_write_state_result.should_write",
]


class C08SaveFileReaderCustomChunkShouldWriteTests(unittest.TestCase):
    def test_c08_save_file_reader_custom_chunk_should_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveFileReader.CustomChunk.shouldWrite() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'SaveFileReader.CustomChunk.shouldWrite()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceSaveIOState.source_save_file_reader_custom_chunk_should_write_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveFileReaderCustomChunkShouldWriteProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_save_file_reader_custom_chunk_should_write_registration',
            'test_all_c08_save_file_reader_custom_chunk_should_write_input_evidence_is_exact',
            'test_save_file_reader_custom_chunk_should_write_state',
            'test_reference_graph_and_actual_c08_save_file_reader_custom_chunk_should_write',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_custom_chunk_should_write_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_save_file_reader_custom_chunk_should_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_custom_chunk_should_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_custom_chunk_should_write_state(self):
        state = SOURCESAVEIOSTATE_STATE.read_text(encoding='utf-8')
        #         default boolean shouldWrite(){
        #             return true;
        #         }
        self.assertIn('static func source_save_file_reader_custom_chunk_should_write_state() -> Dictionary:', state)
        self.assertIn('return {"should_write": true}', state)
        self.assertLess(
            state.index('static func source_save_io_get_version_state('),
            state.index('static func source_save_file_reader_custom_chunk_should_write_state('),
        )
        self.assertLess(
            state.index('static func source_save_file_reader_custom_chunk_should_write_state('),
            state.index('static func source_save_file_reader_custom_chunk_write_net_state('),
        )
        proof = C08SAVEFILEREADERCUSTOMCHUNKSHOULDWRITEPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_custom_chunk_should_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderCustomChunkShouldWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_CUSTOM_CHUNK_SHOULD_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
