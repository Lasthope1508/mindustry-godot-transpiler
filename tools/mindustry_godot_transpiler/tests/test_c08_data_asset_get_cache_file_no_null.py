import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetGetCacheFileNoNullProof.gd'

PROOF_KEYS = ['override_returned', 'cache_hit_returned', 'miss_throws_message', 'null_hash_throws', 'error_mentions_path', 'success_has_no_error', 'no_null_deterministic', 'no_null_stateless_across_calls']

EXPECTED_EXPRS = ['    public Fi getCacheFileNoNull(){', '        Fi file = getCacheFile();', '        if(file == null) throw new RuntimeException("Cache file for asset " + path + " not found!");', '        return file;']

INPUT_SYMBOLS = ['source_data_asset_get_cache_file_no_null_input.override_cache_file', 'source_data_asset_get_cache_file_no_null_input.string_hash', 'source_data_asset_get_cache_file_no_null_input.file_by_hash', 'source_data_asset_get_cache_file_no_null_input.path', 'source_data_asset_get_cache_file_no_null_result.cache_file', 'source_data_asset_get_cache_file_no_null_result.error']


class C08DataAssetGetCacheFileNoNullTests(unittest.TestCase):
    def test_c08_data_asset_get_cache_file_no_null_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAsset.getCacheFileNoNull()', ledger['N2671']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2671']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_get_cache_file_no_null_state', ledger['N2671']['godot_owner'])
        self.assertIn('/root/C08DataAssetGetCacheFileNoNullProof', ledger['N2671']['runtime_proof'])
        for name in ['test_c08_data_asset_get_cache_file_no_null_registration', 'test_all_c08_data_asset_get_cache_file_no_null_input_evidence_is_exact', 'test_data_asset_get_cache_file_no_null_state', 'test_reference_graph_and_actual_c08_data_asset_get_cache_file_no_null']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2671']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_get_cache_file_no_null_state'))
        self.assertTrue(ledger['N2671']['deferred_exprs'])

    def test_all_c08_data_asset_get_cache_file_no_null_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_get_cache_file_no_null_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2671']['exact_exprs'], expr)

    def test_data_asset_get_cache_file_no_null_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_asset_is_cached_state'), state_text.index('static func source_data_asset_get_cache_file_no_null_state'))
        self.assertLess(state_text.index('static func source_data_asset_get_cache_file_no_null_state'), state_text.index('static func source_data_asset_get_cache_file_state'))
        self.assertIn('static func source_data_asset_get_cache_file_no_null_state(override_cache_file: Variant, string_hash: Variant, file_by_hash: Dictionary, path: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_get_cache_file_no_null(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetGetCacheFileNoNullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_GET_CACHE_FILE_NO_NULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
