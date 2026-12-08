import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_MANAGER_STATE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerGetImagesProof.gd'

PROOF_KEYS = [
    'get_images_returns_input_array',
    'get_images_returns_empty_for_empty',
    'get_images_is_array',
    'get_images_returns_one_key_envelope',
    'get_images_result_has_assets_key',
    'get_images_deterministic',
    'get_images_stateless_across_calls',
    'get_images_delegates_to_get_assets',
]

EXPECTED_EXPRS = [
    '    public Seq<ImageAsset> getImages(){',
    '        return getAssets(DataAssetType.image);',
    'public class DataManager{',
]


class C08DataManagerGetImagesTests(unittest.TestCase):
    def test_c08_data_manager_get_images_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataManager.getImages() (DataManager.java:285-287) is one of
        # the eleven bundled methods of N2619
        # (batch C8-28 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'DataManager.getImages()',
            ledger['N2619']['java_method'],
        )
        for symbol_name in [
                'source_data_manager_get_images_state_input.type_assets',
                'source_data_manager_get_images_state_result.assets',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2619']['source_symbols'],
                )
        self.assertIn(
            'SourceDataManagerState.source_data_manager_get_images_state',
            ledger['N2619']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataManagerGetImagesProof',
            ledger['N2619']['runtime_proof'],
        )
        for name in [
                'test_c08_data_manager_get_images_registration',
                'test_all_c08_data_manager_get_images_input_evidence_is_exact',
                'test_data_manager_get_images_state',
                'test_reference_graph_and_actual_c08_data_manager_get_images',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2619']['tests'])
        for symbol_name in [
                'source_data_manager_get_images_state_input.type_assets',
                'source_data_manager_get_images_state_result.assets',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_get_images_state'))
        self.assertTrue(ledger['N2619']['deferred_exprs'])

    def test_all_c08_data_manager_get_images_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_data_manager_get_images_state_input.type_assets',
                'source_data_manager_get_images_state_result.assets',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_get_images_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2619']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_get_images_state(self):
        gd_state = DATA_MANAGER_STATE.read_text(encoding='utf-8')
        # DataManager.getImages() (DataManager.java:285-287):
        # the GD function follows the frame of the
        # C8-26 SLOT-A9 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_data_manager_get_images_state(type_assets: Array) -> Dictionary:', gd_state)
        self.assertIn('return source_data_manager_get_assets_state(type_assets)', gd_state)
        self.assertLess(gd_state.index('static func source_data_manager_get_images_state'), gd_state.index('static func source_data_manager_get_patches_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_get_images(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerGetImagesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_GET_IMAGES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
