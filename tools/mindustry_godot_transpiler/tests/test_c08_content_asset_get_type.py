import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_ASSET_STATE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetGetTypeProof.gd'

PROOF_KEYS = ['content_asset_type_is_content', 'content_asset_type_is_not_bundle', 'content_asset_type_has_enum_prefix', 'content_asset_type_suffix_is_content', 'content_asset_type_is_string', 'content_asset_type_envelope_single_key', 'content_asset_type_deterministic', 'content_asset_type_is_not_empty']

EXPECTED_EXPRS = ['    public DataAssetType getType(){', '        return DataAssetType.content;', 'public class ContentAsset extends DataAsset{']


class C08ContentAssetGetTypeTests(unittest.TestCase):
    def test_c08_content_asset_get_type_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentAsset.getType() is one of the ten bundled methods of
        # N2621 (batch C8-29 SLOT-A6, Tier A -- the C8-28
        # DataAsset family). Frame: the GD function receives
        # precomputed values and returns the envelope.
        self.assertIn(
            'ContentAsset.getType()',
            ledger['N2621']['java_method'],
        )
        for symbol_name in ['source_content_asset_get_type_state_result.type']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2621']['source_symbols'],
                )
        self.assertIn(
            'SourceDataAssetState.source_content_asset_get_type_state',
            ledger['N2621']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentAssetGetTypeProof',
            ledger['N2621']['runtime_proof'],
        )
        for name in [
                'test_c08_content_asset_get_type_registration',
                'test_all_c08_content_asset_get_type_input_evidence_is_exact',
                'test_content_asset_get_type_state',
                'test_reference_graph_and_actual_c08_content_asset_get_type',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2621']['tests'])
        for symbol_name in ['source_content_asset_get_type_state_result.type']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_get_type_state'))
        self.assertTrue(ledger['N2621']['deferred_exprs'])

    def test_all_c08_content_asset_get_type_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_content_asset_get_type_state_result.type']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_get_type_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2621']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_get_type_state(self):
        gd_state = DATA_ASSET_STATE.read_text(encoding='utf-8')
        # ContentAsset.getType(): the GD function follows the frame of the
        # C8-26 SLOT-A11 draft: precomputed values in, result
        # envelope out. Function order in the GD file follows the
        # Java order within the family.
        self.assertIn('static func source_content_asset_get_type_state() -> Dictionary:', gd_state)
        self.assertLess(gd_state.index('static func source_content_asset_get_type_state'), gd_state.index('static func source_image_asset_get_type_state'))
        self.assertLess(gd_state.index('static func source_bundle_asset_get_type_state'), gd_state.index('static func source_content_asset_get_type_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_get_type(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetGetTypeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_GET_TYPE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
