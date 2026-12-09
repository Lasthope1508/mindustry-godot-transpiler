import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetIsCachedProof.gd'

PROOF_KEYS = ['is_cached_override', 'is_cached_hash_hit', 'is_cached_hash_miss', 'is_cached_no_hash', 'is_cached_one_key_envelope', 'is_cached_result_is_bool', 'is_cached_deterministic', 'is_cached_stateless_across_calls']

EXPECTED_EXPRS = ['    public boolean isCached(){', '        return overrideCacheFile != null || (stringHash != null && Vars.assetCache.has(stringHash));', 'public abstract class DataAsset implements Comparable<DataAsset>{']


class C08DataAssetIsCachedTests(unittest.TestCase):
    def test_c08_data_asset_is_cached_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataAsset.isCached() (mod/data/DataAsset.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'DataAsset.isCached()',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_data_asset_is_cached_state_input.override_cache_file_present', 'source_data_asset_is_cached_state_input.string_hash_present', 'source_data_asset_is_cached_state_input.asset_cache_has_hash', 'source_data_asset_is_cached_state_result.is_cached']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceDataAssetState.source_data_asset_is_cached_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataAssetIsCachedProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_data_asset_is_cached_registration', 'test_all_c08_data_asset_is_cached_input_evidence_is_exact', 'test_data_asset_is_cached_state', 'test_reference_graph_and_actual_c08_data_asset_is_cached']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_data_asset_is_cached_state_input.override_cache_file_present', 'source_data_asset_is_cached_state_input.string_hash_present', 'source_data_asset_is_cached_state_input.asset_cache_has_hash', 'source_data_asset_is_cached_state_result.is_cached']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_is_cached_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_data_asset_is_cached_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_data_asset_is_cached_state_input.override_cache_file_present', 'source_data_asset_is_cached_state_input.string_hash_present', 'source_data_asset_is_cached_state_input.asset_cache_has_hash', 'source_data_asset_is_cached_state_result.is_cached']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_is_cached_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/DataAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_is_cached_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # DataAsset.isCached() (mod/data/DataAsset.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_data_asset_is_cached_state(override_cache_file_present: bool, string_hash_present: bool, asset_cache_has_hash: bool) -> Dictionary:', state_text)
        self.assertIn('return {"is_cached": override_cache_file_present or (string_hash_present and asset_cache_has_hash)}', state_text)
        self.assertLess(state_text.index('static func source_data_asset_is_always_embedded_state'), state_text.index('static func source_data_asset_is_cached_state'))
        self.assertLess(state_text.index('static func source_data_asset_is_cached_state'), state_text.index('static func source_data_asset_to_string_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_is_cached(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetIsCachedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_IS_CACHED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
