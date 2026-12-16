import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetReadFromZipProof.gd'

PROOF_KEYS = ['zip_sets_path', 'zip_sets_name', 'zip_hashes_data', 'zip_ops', 'zip_embedded_throws_before_set_path', 'zip_error_keeps_new_path', 'zip_error_no_hash', 'zip_wrote_flag']

EXPECTED_EXPRS = ['        if(isAlwaysEmbedded()) throw new UnsupportedOperationException("Always-embedded assets need custom implementations for reading.");', '        updateData(file.readBytes());']

INPUT_SYMBOLS = ['source_data_asset_read_from_zip_state_input.path', 'source_data_asset_read_from_zip_state_input.file', 'source_data_asset_read_from_zip_state_input.file_bytes', 'source_data_asset_read_from_zip_state_input.type_embedded', 'source_data_asset_read_from_zip_state_input.old_path', 'source_data_asset_read_from_zip_state_input.old_name', 'source_data_asset_read_from_zip_state_input.hash_to_file', 'source_data_asset_read_from_zip_state_input.cache_directory', 'source_data_asset_read_from_zip_state_input.existing_file_length', 'source_data_asset_read_from_zip_state_input.error', 'source_data_asset_read_from_zip_state_result.path', 'source_data_asset_read_from_zip_state_result.name', 'source_data_asset_read_from_zip_state_result.byte_hash', 'source_data_asset_read_from_zip_state_result.string_hash', 'source_data_asset_read_from_zip_state_result.hash_to_file', 'source_data_asset_read_from_zip_state_result.wrote', 'source_data_asset_read_from_zip_state_result.ops', 'source_data_asset_read_from_zip_state_result.error']


class C08DataAssetReadFromZipTests(unittest.TestCase):
    def test_c08_data_asset_read_from_zip_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAsset.readFromZip(String, Fi)', ledger['N2808']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2808']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_read_from_zip_state', ledger['N2808']['godot_owner'])
        self.assertIn('/root/C08DataAssetReadFromZipProof', ledger['N2808']['runtime_proof'])
        for name in ['test_c08_data_asset_read_from_zip_registration', 'test_all_c08_data_asset_read_from_zip_input_evidence_is_exact', 'test_data_asset_read_from_zip_state', 'test_reference_graph_and_actual_c08_data_asset_read_from_zip']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2808']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_read_from_zip_state'))
        self.assertTrue(ledger['N2808']['deferred_exprs'])

    def test_all_c08_data_asset_read_from_zip_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_read_from_zip_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/DataAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2808']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_read_from_zip_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_asset_get_cache_file_state('), state_text.index('static func source_data_asset_read_from_zip_state('))
        self.assertLess(state_text.index('static func source_data_asset_read_from_zip_state('), state_text.index('static func source_data_asset_read_override_state('))
        self.assertIn('static func source_data_asset_read_from_zip_state(path: String, file: Variant, file_bytes: Array, type_embedded: bool, old_path: String, old_name: String, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int, error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_read_from_zip(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetReadFromZipProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_READ_FROM_ZIP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
