import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetGetCacheFileProof.gd'

PROOF_KEYS = ['override_wins_over_cache', 'cache_hit_by_hash', 'cache_miss_returns_null', 'null_hash_returns_null', 'get_cache_file_one_key_envelope', 'get_cache_file_deterministic', 'get_cache_file_stateless_across_calls', 'result_has_cache_file_key']

EXPECTED_EXPRS = ['public abstract class DataAsset implements Comparable<DataAsset>{', '    public @Nullable Fi getCacheFile(){', '        return overrideCacheFile != null ? overrideCacheFile : Vars.assetCache.get(stringHash);']

INPUT_SYMBOLS = ['source_data_asset_get_cache_file_input.override_cache_file', 'source_data_asset_get_cache_file_input.string_hash', 'source_data_asset_get_cache_file_input.file_by_hash', 'source_data_asset_get_cache_file_result.cache_file']


class C08DataAssetGetCacheFileTests(unittest.TestCase):
    def test_c08_data_asset_get_cache_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAsset.getCacheFile()', ledger['N2671']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2671']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_get_cache_file_state', ledger['N2671']['godot_owner'])
        self.assertIn('/root/C08DataAssetGetCacheFileProof', ledger['N2671']['runtime_proof'])
        for name in ['test_c08_data_asset_get_cache_file_registration', 'test_all_c08_data_asset_get_cache_file_input_evidence_is_exact', 'test_data_asset_get_cache_file_state', 'test_reference_graph_and_actual_c08_data_asset_get_cache_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2671']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_get_cache_file_state'))
        self.assertTrue(ledger['N2671']['deferred_exprs'])

    def test_all_c08_data_asset_get_cache_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_get_cache_file_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2671']['exact_exprs'], expr)

    def test_data_asset_get_cache_file_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_asset_get_cache_file_no_null_state'), state_text.index('static func source_data_asset_get_cache_file_state'))
        self.assertLess(state_text.index('static func source_data_asset_get_cache_file_state'), state_text.index('static func source_data_asset_to_string_state'))
        self.assertIn('static func source_data_asset_get_cache_file_state(override_cache_file: Variant, string_hash: Variant, file_by_hash: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_get_cache_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetGetCacheFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_GET_CACHE_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
