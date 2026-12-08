import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCESAVEIOSTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
C08SAVEFILEREADERCUSTOMCHUNKWRITENETPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderCustomChunkWriteNetProof.gd'

PROOF_KEYS = [
    "write_net_returns_true",
    "write_net_result_is_bool",
    "write_net_is_bool_not_int",
    "write_net_returns_one_key_envelope",
    "write_net_result_has_write_net_key",
    "write_net_deterministic",
    "write_net_stateless_across_calls",
    "write_net_not_null",
]

EXPECTED_EXPRS = [
    "        default boolean writeNet(){",
    "            return true;",
    "    public interface CustomChunk{",
]

INPUT_SYMBOLS = [
    "source_save_file_reader_custom_chunk_write_net_state_result.write_net",
]


class C08SaveFileReaderCustomChunkWriteNetTests(unittest.TestCase):
    def test_c08_save_file_reader_custom_chunk_write_net_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveFileReader.CustomChunk.writeNet() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'SaveFileReader.CustomChunk.writeNet()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceSaveIOState.source_save_file_reader_custom_chunk_write_net_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveFileReaderCustomChunkWriteNetProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_save_file_reader_custom_chunk_write_net_registration',
            'test_all_c08_save_file_reader_custom_chunk_write_net_input_evidence_is_exact',
            'test_save_file_reader_custom_chunk_write_net_state',
            'test_reference_graph_and_actual_c08_save_file_reader_custom_chunk_write_net',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_custom_chunk_write_net_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_save_file_reader_custom_chunk_write_net_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_file_reader_custom_chunk_write_net_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_custom_chunk_write_net_state(self):
        state = SOURCESAVEIOSTATE_STATE.read_text(encoding='utf-8')
        #         default boolean writeNet(){
        #             return true;
        #         }
        self.assertIn('static func source_save_file_reader_custom_chunk_write_net_state() -> Dictionary:', state)
        self.assertIn('return {"write_net": true}', state)
        self.assertLess(
            state.index('static func source_save_file_reader_custom_chunk_should_write_state('),
            state.index('static func source_save_file_reader_custom_chunk_write_net_state('),
        )
        proof = C08SAVEFILEREADERCUSTOMCHUNKWRITENETPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_custom_chunk_write_net(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderCustomChunkWriteNetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_CUSTOM_CHUNK_WRITE_NET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
