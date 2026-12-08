import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_ASSET_STATE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetCompareToProof.gd'

PROOF_KEYS = ['data_asset_compare_to_lower_ordinal_negative', 'data_asset_compare_to_higher_ordinal_positive', 'data_asset_compare_to_same_type_path_less', 'data_asset_compare_to_same_type_path_greater', 'data_asset_compare_to_equal_is_zero', 'data_asset_compare_to_ordinal_beats_path', 'data_asset_compare_to_result_is_int', 'data_asset_compare_to_envelope_single_key']

EXPECTED_EXPRS = ['    public int compareTo(DataAsset asset){', '        int cmp = getType().compareTo(asset.getType());', '        if(cmp != 0) return cmp;', '        return path.compareTo(asset.path);', 'public abstract class DataAsset implements Comparable<DataAsset>{']


class C08DataAssetCompareToTests(unittest.TestCase):
    def test_c08_data_asset_compare_to_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataAsset.compareTo(DataAsset) is one of the ten bundled methods of
        # N2621 (batch C8-29 SLOT-A6, Tier A -- the C8-28
        # DataAsset family). Frame: the GD function receives
        # precomputed values and returns the envelope.
        self.assertIn(
            'DataAsset.compareTo(DataAsset)',
            ledger['N2621']['java_method'],
        )
        for symbol_name in ['source_data_asset_compare_to_state_input.type_ordinal', 'source_data_asset_compare_to_state_input.other_type_ordinal', 'source_data_asset_compare_to_state_input.path', 'source_data_asset_compare_to_state_input.other_path', 'source_data_asset_compare_to_state_result.compare_to']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2621']['source_symbols'],
                )
        self.assertIn(
            'SourceDataAssetState.source_data_asset_compare_to_state',
            ledger['N2621']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataAssetCompareToProof',
            ledger['N2621']['runtime_proof'],
        )
        for name in [
                'test_c08_data_asset_compare_to_registration',
                'test_all_c08_data_asset_compare_to_input_evidence_is_exact',
                'test_data_asset_compare_to_state',
                'test_reference_graph_and_actual_c08_data_asset_compare_to',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2621']['tests'])
        for symbol_name in ['source_data_asset_compare_to_state_input.type_ordinal', 'source_data_asset_compare_to_state_input.other_type_ordinal', 'source_data_asset_compare_to_state_input.path', 'source_data_asset_compare_to_state_input.other_path', 'source_data_asset_compare_to_state_result.compare_to']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_compare_to_state'))
        self.assertTrue(ledger['N2621']['deferred_exprs'])

    def test_all_c08_data_asset_compare_to_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_data_asset_compare_to_state_input.type_ordinal', 'source_data_asset_compare_to_state_input.other_type_ordinal', 'source_data_asset_compare_to_state_input.path', 'source_data_asset_compare_to_state_input.other_path', 'source_data_asset_compare_to_state_result.compare_to']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_compare_to_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/DataAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2621']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_compare_to_state(self):
        gd_state = DATA_ASSET_STATE.read_text(encoding='utf-8')
        # DataAsset.compareTo(DataAsset): the GD function follows the frame of the
        # C8-26 SLOT-A11 draft: precomputed values in, result
        # envelope out. Function order in the GD file follows the
        # Java order within the family.
        self.assertIn('static func source_data_asset_compare_to_state(type_ordinal: int, other_type_ordinal: int, path: String, other_path: String) -> Dictionary:', gd_state)
        self.assertLess(gd_state.index('static func source_data_asset_to_string_state'), gd_state.index('static func source_data_asset_compare_to_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_compare_to(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetCompareToProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_COMPARE_TO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
