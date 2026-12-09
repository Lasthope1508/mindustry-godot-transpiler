import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetCacheGetProof.gd'

PROOF_KEYS = ['asset_cache_get_found', 'asset_cache_get_missing_is_null', 'asset_cache_get_null_hash_is_null', 'asset_cache_get_empty_map_is_null', 'asset_cache_get_one_key_envelope', 'asset_cache_get_result_is_string', 'asset_cache_get_deterministic', 'asset_cache_get_stateless_across_calls']

EXPECTED_EXPRS = ['    public synchronized @Nullable Fi get(String shaHash){', '        if(shaHash == null) return null;', '        return hashToFile.get(shaHash);', 'public class DataAssetCache{']


class C08DataAssetCacheGetTests(unittest.TestCase):
    def test_c08_data_asset_cache_get_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataAssetCache.get(String) (mod/DataAssetCache.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'DataAssetCache.get(String)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_data_asset_cache_get_state_input.sha_hash', 'source_data_asset_cache_get_state_input.file_by_hash', 'source_data_asset_cache_get_state_result.file']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceDataAssetState.source_data_asset_cache_get_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataAssetCacheGetProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_data_asset_cache_get_registration', 'test_all_c08_data_asset_cache_get_input_evidence_is_exact', 'test_data_asset_cache_get_state', 'test_reference_graph_and_actual_c08_data_asset_cache_get']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_data_asset_cache_get_state_input.sha_hash', 'source_data_asset_cache_get_state_input.file_by_hash', 'source_data_asset_cache_get_state_result.file']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_get_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_data_asset_cache_get_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_data_asset_cache_get_state_input.sha_hash', 'source_data_asset_cache_get_state_input.file_by_hash', 'source_data_asset_cache_get_state_result.file']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_get_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataAssetCache.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_cache_get_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # DataAssetCache.get(String) (mod/DataAssetCache.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_data_asset_cache_get_state(sha_hash: Variant, file_by_hash: Dictionary) -> Dictionary:', state_text)
        self.assertIn('return {"file": null if sha_hash == null else file_by_hash.get(sha_hash, null)}', state_text)
        self.assertLess(state_text.index('static func source_patch_asset_to_string_state'), state_text.index('static func source_data_asset_cache_get_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_cache_get(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetCacheGetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_CACHE_GET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
