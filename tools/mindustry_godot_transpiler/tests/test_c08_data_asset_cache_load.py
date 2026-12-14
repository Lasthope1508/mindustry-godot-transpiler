import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetCacheLoadProof.gd'

PROOF_KEYS = ['data_asset_cache_load_basic', 'data_asset_cache_load_count', 'data_asset_cache_load_no_clear', 'data_asset_cache_load_duplicate_overwrites', 'data_asset_cache_load_empty', 'data_asset_cache_load_basename_key', 'data_asset_cache_load_input_not_mutated', 'data_asset_cache_load_overwrites_existing']

EXPECTED_EXPRS = ['    public void load(){', '        for(Fi file : Vars.assetCacheDirectory.list()){', '            hashToFile.put(file.name(), file);']

INPUT_SYMBOLS = ['source_data_asset_cache_load_state_input.files', 'source_data_asset_cache_load_state_input.hash_to_file', 'source_data_asset_cache_load_state_result.hash_to_file', 'source_data_asset_cache_load_state_result.loaded']


class C08DataAssetCacheLoadTests(unittest.TestCase):
    def test_c08_data_asset_cache_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAssetCache.load()', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_cache_load_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08DataAssetCacheLoadProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_data_asset_cache_load_registration', 'test_all_c08_data_asset_cache_load_input_evidence_is_exact', 'test_data_asset_cache_load_state', 'test_reference_graph_and_actual_c08_data_asset_cache_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_load_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_data_asset_cache_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataAssetCache.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_cache_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_asset_cache_load_state(files: Array, hash_to_file: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_data_asset_cache_load_state("),
            state.index("static func source_data_asset_cache_add_override_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_cache_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetCacheLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_CACHE_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
