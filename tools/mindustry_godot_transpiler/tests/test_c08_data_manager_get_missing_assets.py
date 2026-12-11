import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerGetMissingAssetsProof.gd'

PROOF_KEYS = ['get_missing_assets_selected', 'get_missing_assets_cached_excluded', 'get_missing_assets_override_counts_cached', 'get_missing_assets_hash_in_cache_counts', 'get_missing_assets_hash_not_in_cache_missing', 'get_missing_assets_order_kept', 'get_missing_assets_empty_input', 'get_missing_assets_one_key_envelope']

EXPECTED_EXPRS = ['    public Seq<DataAsset> getMissingAssets(){', '        return orderedExternalAssets.select(d -> !d.isCached());', 'public class DataManager{']

INPUT_SYMBOLS = ['source_data_manager_get_missing_assets_input.ordered_external_assets', 'source_data_manager_get_missing_assets_result.missing_assets']


class C08DataManagerGetMissingAssetsTests(unittest.TestCase):
    def test_c08_data_manager_get_missing_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataManager.getMissingAssets()', ledger['N2684']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2684']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_manager_get_missing_assets_state', ledger['N2684']['godot_owner'])
        self.assertIn('/root/C08DataManagerGetMissingAssetsProof', ledger['N2684']['runtime_proof'])
        for name in ['test_c08_data_manager_get_missing_assets_registration', 'test_all_c08_data_manager_get_missing_assets_input_evidence_is_exact', 'test_data_manager_get_missing_assets_state', 'test_reference_graph_and_actual_c08_data_manager_get_missing_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2684']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_get_missing_assets_state'))
        self.assertTrue(ledger['N2684']['deferred_exprs'])

    def test_all_c08_data_manager_get_missing_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_get_missing_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2684']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_get_missing_assets_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_manager_get_missing_assets_state('), state_text.index('static func source_data_manager_get_all_assets_state('))
        self.assertIn('static func source_data_manager_get_missing_assets_state(ordered_external_assets: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_get_missing_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerGetMissingAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_GET_MISSING_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
