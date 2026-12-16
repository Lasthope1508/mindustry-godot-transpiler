import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetGetDataProof.gd'

PROOF_KEYS = ['gd_throws_unsupported', 'gd_message_not_implemented', 'gd_data_is_null', 'gd_second_call_same', 'gd_has_error_key', 'gd_has_data_key', 'gd_error_is_string', 'gd_data_not_empty_array']

EXPECTED_EXPRS = ['    public byte[] getData(){', '        throw new UnsupportedOperationException("Not implemented");']

INPUT_SYMBOLS = ['source_data_asset_get_data_state_result.data', 'source_data_asset_get_data_state_result.error']


class DataAssetGetDataTests(unittest.TestCase):
    def test_c08_data_asset_get_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAsset.getData()', ledger['N2816']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2816']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_get_data_state', ledger['N2816']['godot_owner'])
        self.assertIn('/root/C08DataAssetGetDataProof', ledger['N2816']['runtime_proof'])
        for name in ['test_c08_data_asset_get_data_registration', 'test_all_c08_data_asset_get_data_input_evidence_is_exact', 'test_data_asset_get_data_state', 'test_reference_graph_and_actual_c08_data_asset_get_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2816']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_get_data_state'))
        self.assertTrue(ledger['N2816']['deferred_exprs'])

    def test_all_c08_data_asset_get_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_get_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/DataAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2816']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_get_data_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_asset_get_full_path_state('), state_text.index('static func source_data_asset_get_data_state('))
        self.assertLess(state_text.index('static func source_data_asset_get_data_state('), state_text.index('static func source_data_asset_is_always_embedded_state('))
        self.assertIn('static func source_data_asset_get_data_state() -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_get_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetGetDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_GET_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
