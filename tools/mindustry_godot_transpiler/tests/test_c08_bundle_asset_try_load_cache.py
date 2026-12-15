import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BundleAssetTryLoadCacheProof.gd'

PROOF_KEYS = ['try_load_cached_early_return', 'try_load_no_file_empty_map', 'try_load_loads_bundle', 'try_load_ops_order', 'try_load_error_keeps_empty_map', 'try_load_error_logs', 'try_load_no_load_without_file', 'try_load_cached_identity']

EXPECTED_EXPRS = ['public class BundleAsset extends DataAsset{', '    public void tryLoadCache(){', '        if(cachedBundle != null) return;', '            cachedBundle = new OrderedMap<>();', '            Fi file = getCacheFile();', '            if(file != null){', '                PropertiesUtils.load(cachedBundle, file.reader());']

INPUT_SYMBOLS = ['source_bundle_asset_try_load_cache_state_input.cached_bundle', 'source_bundle_asset_try_load_cache_state_input.cache_file', 'source_bundle_asset_try_load_cache_state_input.loaded_bundle', 'source_bundle_asset_try_load_cache_state_input.error', 'source_bundle_asset_try_load_cache_state_result.cached_bundle', 'source_bundle_asset_try_load_cache_state_result.ops']


class C08BundleAssetTryLoadCacheTests(unittest.TestCase):
    def test_c08_bundle_asset_try_load_cache_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BundleAsset.tryLoadCache()', ledger['N2790']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2790']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_bundle_asset_try_load_cache_state', ledger['N2790']['godot_owner'])
        self.assertIn('/root/C08BundleAssetTryLoadCacheProof', ledger['N2790']['runtime_proof'])
        for name in ['test_c08_bundle_asset_try_load_cache_registration', 'test_all_c08_bundle_asset_try_load_cache_input_evidence_is_exact', 'test_bundle_asset_try_load_cache_state', 'test_reference_graph_and_actual_c08_bundle_asset_try_load_cache']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2790']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_bundle_asset_try_load_cache_state'))
        self.assertTrue(ledger['N2790']['deferred_exprs'])

    def test_all_c08_bundle_asset_try_load_cache_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_bundle_asset_try_load_cache_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/BundleAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2790']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_bundle_asset_try_load_cache_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_bundle_asset_try_load_cache_state('), state_text.index('static func source_bundle_asset_update_data_state('))
        self.assertIn('static func source_bundle_asset_try_load_cache_state(cached_bundle: Variant, cache_file: Variant, loaded_bundle: Variant, error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_bundle_asset_try_load_cache(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BundleAssetTryLoadCacheProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUNDLE_ASSET_TRY_LOAD_CACHE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
