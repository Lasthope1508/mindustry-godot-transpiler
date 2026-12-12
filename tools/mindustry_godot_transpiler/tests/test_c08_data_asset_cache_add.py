import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetCacheAddProof.gd'

PROOF_KEYS = ['abc_hash', 'abc_name_and_file', 'empty_bytes_hash', 'empty_no_write_missing_file', 'write_when_length_differs', 'no_write_same_length', 'map_put_and_input_kept', 'binary_bytes']

EXPECTED_EXPRS = ['    /** @return the hash */', '    public synchronized byte[] add(byte[] bytes){', '        byte[] hash = Streams.sha256(bytes);', '        String name = encodeHash(hash);', '        Fi file = Vars.assetCacheDirectory.child(name);', "        //avoid unnecessary disk writes when adding an asset that already exists. TODO: it's possible the file may be corrupted even if length matches?", '        if(file.length() != bytes.length){', '            file.writeBytes(bytes);', '        }', '        hashToFile.put(name, file);', '        return hash;', '    }']

INPUT_SYMBOLS = ['source_data_asset_cache_add_input.bytes', 'source_data_asset_cache_add_input.hash_to_file', 'source_data_asset_cache_add_input.cache_directory', 'source_data_asset_cache_add_input.existing_file_length', 'source_data_asset_cache_add_result.hash', 'source_data_asset_cache_add_result.name', 'source_data_asset_cache_add_result.file', 'source_data_asset_cache_add_result.hash_to_file', 'source_data_asset_cache_add_result.wrote']


class C08DataAssetCacheAddTests(unittest.TestCase):
    def test_c08_data_asset_cache_add_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAssetCache.add(byte[])', ledger['N2723']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2723']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_cache_add_state', ledger['N2723']['godot_owner'])
        self.assertIn('/root/C08DataAssetCacheAddProof', ledger['N2723']['runtime_proof'])
        for name in ['test_c08_data_asset_cache_add_registration', 'test_all_c08_data_asset_cache_add_input_evidence_is_exact', 'test_data_asset_cache_add_state', 'test_reference_graph_and_actual_c08_data_asset_cache_add']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2723']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_add_state'))
        self.assertTrue(ledger['N2723']['deferred_exprs'])

    def test_all_c08_data_asset_cache_add_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_add_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2723']['exact_exprs'], expr)

    def test_data_asset_cache_add_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_asset_cache_add_override_state('), state_text.index('static func source_data_asset_cache_add_state('))
        self.assertLess(state_text.index('static func source_data_asset_cache_add_state('), state_text.index('static func source_data_asset_cache_get_state('))
        self.assertIn('static func source_data_asset_cache_add_state(bytes: Array, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_cache_add(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetCacheAddProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_CACHE_ADD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
