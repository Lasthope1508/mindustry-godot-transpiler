import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetCompareToProof.gd'

PROOF_KEYS = ['content_type_diff', 'content_type_reverse', 'same_type_path', 'non_content_super', 'super_type_diff', 'path_magnitude', 'equal_zero', 'null_asset_npe']

EXPECTED_EXPRS = ['        if(asset instanceof ContentAsset cont){', '            int cmp = type.compareTo(cont.type);', '            if(cmp != 0) return cmp;', '        return super.compareTo(asset);']

INPUT_SYMBOLS = ['source_content_asset_compare_to_state_input.asset_present', 'source_content_asset_compare_to_state_input.type_ordinal', 'source_content_asset_compare_to_state_input.other_is_content', 'source_content_asset_compare_to_state_input.other_content_type_ordinal', 'source_content_asset_compare_to_state_input.other_asset_type_ordinal', 'source_content_asset_compare_to_state_input.path', 'source_content_asset_compare_to_state_input.other_path', 'source_content_asset_compare_to_state_result.compare_to', 'source_content_asset_compare_to_state_result.content_cmp_evaluated', 'source_content_asset_compare_to_state_result.super_evaluated', 'source_content_asset_compare_to_state_result.error']


class C08ContentAssetCompareToTests(unittest.TestCase):
    def test_c08_content_asset_compare_to_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentAsset.compareTo(DataAsset)', ledger['N2873']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2873']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_content_asset_compare_to_state', ledger['N2873']['godot_owner'])
        self.assertIn('/root/C08ContentAssetCompareToProof', ledger['N2873']['runtime_proof'])
        for name in ['test_c08_content_asset_compare_to_registration', 'test_all_c08_content_asset_compare_to_input_evidence_is_exact', 'test_content_asset_compare_to_state', 'test_reference_graph_and_actual_c08_content_asset_compare_to']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2873']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataAssetState.source_content_asset_compare_to_state'))
        self.assertTrue(ledger['N2873']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2621' in d for d in ledger['N2873']['deferred_exprs']))

    def test_all_c08_content_asset_compare_to_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_compare_to_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2873']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_compare_to_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_content_asset_compare_to_state(', state)
        self.assertLess(state.index('static func source_content_asset_write_state('), state.index('static func source_content_asset_compare_to_state('))
        self.assertLess(state.index('static func source_content_asset_compare_to_state('), state.index('static func source_image_asset_is_generated_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_compare_to(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetCompareToProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_COMPARE_TO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
