import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionAddCustomChunkProof.gd'

PROOF_KEYS = ['add_custom_chunk_registered', 'add_custom_chunk_overwrite', 'add_custom_chunk_size_kept_on_overwrite', 'add_custom_chunk_input_unmutated', 'add_custom_chunk_null_chunk_stored', 'add_custom_chunk_other_entries_kept', 'add_custom_chunk_empty_map', 'add_custom_chunk_one_key_envelope']

EXPECTED_EXPRS = ['    public static void addCustomChunk(String name, CustomChunk chunk){', '        customChunks.put(name, chunk);', 'public abstract class SaveVersion extends SaveFileReader{']

INPUT_SYMBOLS = ['source_save_version_add_custom_chunk_input.custom_chunks', 'source_save_version_add_custom_chunk_input.name', 'source_save_version_add_custom_chunk_input.chunk', 'source_save_version_add_custom_chunk_result.custom_chunks']


class C08SaveVersionAddCustomChunkTests(unittest.TestCase):
    def test_c08_save_version_add_custom_chunk_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.addCustomChunk(String, CustomChunk)', ledger['N2684']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2684']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_add_custom_chunk_state', ledger['N2684']['godot_owner'])
        self.assertIn('/root/C08SaveVersionAddCustomChunkProof', ledger['N2684']['runtime_proof'])
        for name in ['test_c08_save_version_add_custom_chunk_registration', 'test_all_c08_save_version_add_custom_chunk_input_evidence_is_exact', 'test_save_version_add_custom_chunk_state', 'test_reference_graph_and_actual_c08_save_version_add_custom_chunk']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2684']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_add_custom_chunk_state'))
        self.assertTrue(ledger['N2684']['deferred_exprs'])

    def test_all_c08_save_version_add_custom_chunk_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_add_custom_chunk_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2684']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_add_custom_chunk_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save_file_reader_custom_chunk_write_net_state('), state_text.index('static func source_save_version_add_custom_chunk_state('))
        self.assertIn('static func source_save_version_add_custom_chunk_state(custom_chunks: Dictionary, name: String, chunk: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_add_custom_chunk(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionAddCustomChunkProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_ADD_CUSTOM_CHUNK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
