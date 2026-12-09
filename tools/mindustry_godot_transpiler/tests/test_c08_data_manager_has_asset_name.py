import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_MANAGER_STATE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerHasAssetNameProof.gd'

PROOF_KEYS = [
    'has_asset_name_true_for_present_name',
    'has_asset_name_false_for_missing_name',
    'has_asset_name_false_for_empty_assets',
    'has_asset_name_is_bool',
    'has_asset_name_returns_one_key_envelope',
    'has_asset_name_result_has_has_key',
    'has_asset_name_deterministic',
    'has_asset_name_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public boolean hasAssetName(DataAssetType type, String name){',
    '        return getAssets(type).contains(a -> a.name.equals(name));',
    'public class DataManager{',
]


class C08DataManagerHasAssetNameTests(unittest.TestCase):
    def test_c08_data_manager_has_asset_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataManager.hasAssetName(DataAssetType, String) (DataManager.java:255-256) is one of
        # the eight bundled methods of N2614
        # (batch C8-27 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'DataManager.hasAssetName(DataAssetType, String)',
            ledger['N2614']['java_method'],
        )
        for symbol_name in [
                'source_data_manager_has_asset_name_state_input.asset_names',
                'source_data_manager_has_asset_name_state_input.name',
                'source_data_manager_has_asset_name_state_result.has',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2614']['source_symbols'],
                )
        self.assertIn(
            'SourceDataManagerState.source_data_manager_has_asset_name_state',
            ledger['N2614']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataManagerHasAssetNameProof',
            ledger['N2614']['runtime_proof'],
        )
        for name in [
                'test_c08_data_manager_has_asset_name_registration',
                'test_all_c08_data_manager_has_asset_name_input_evidence_is_exact',
                'test_data_manager_has_asset_name_state',
                'test_reference_graph_and_actual_c08_data_manager_has_asset_name',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2614']['tests'])
        for symbol_name in [
                'source_data_manager_has_asset_name_state_input.asset_names',
                'source_data_manager_has_asset_name_state_input.name',
                'source_data_manager_has_asset_name_state_result.has',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_has_asset_name_state'))
        self.assertTrue(ledger['N2614']['deferred_exprs'])

    def test_all_c08_data_manager_has_asset_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_data_manager_has_asset_name_state_input.asset_names',
                'source_data_manager_has_asset_name_state_input.name',
                'source_data_manager_has_asset_name_state_result.has',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_has_asset_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2614']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_has_asset_name_state(self):
        gd_state = DATA_MANAGER_STATE.read_text(encoding='utf-8')
        # DataManager.hasAssetName(DataAssetType, String) (DataManager.java:255-256):
        # the GD function follows the frame of the
        # C8-27 SLOT-A4 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_data_manager_has_asset_name_state(asset_names: Array, name: String) -> Dictionary:', gd_state)
        self.assertIn('return {"has": asset_names.has(name)}', gd_state)
        self.assertLess(gd_state.index('static func source_data_manager_has_asset_path_state'), gd_state.index('static func source_data_manager_has_asset_name_state'))
        self.assertLess(gd_state.index('static func source_data_manager_has_asset_name_state'), gd_state.index('static func source_data_manager_has_asset_name_or_path_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_has_asset_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerHasAssetNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_HAS_ASSET_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
