import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetSetHashProof.gd'

PROOF_KEYS = ['set_hash_byte_hash_assigned', 'set_hash_string_hash_encoded', 'set_hash_no_error_on_success', 'set_hash_short_throws', 'set_hash_long_throws', 'set_hash_error_nulls', 'set_hash_delegates_encode', 'set_hash_success_two_key_envelope']

EXPECTED_EXPRS = ['    public void setHash(byte[] value){', '        if(value.length != 32) throw new IllegalArgumentException("hash must be 32 bytes long: " + value.length);', '        byteHash = value;', '        stringHash = DataAssetCache.encodeHash(value);', 'public abstract class DataAsset implements Comparable<DataAsset>{']

INPUT_SYMBOLS = ['source_data_asset_set_hash_input.value', 'source_data_asset_set_hash_result.byte_hash', 'source_data_asset_set_hash_result.string_hash', 'source_data_asset_set_hash_result.error']


class C08DataAssetSetHashTests(unittest.TestCase):
    def test_c08_data_asset_set_hash_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAsset.setHash(byte[])', ledger['N2679']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2679']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_data_asset_set_hash_state', ledger['N2679']['godot_owner'])
        self.assertIn('/root/C08DataAssetSetHashProof', ledger['N2679']['runtime_proof'])
        for name in ['test_c08_data_asset_set_hash_registration', 'test_all_c08_data_asset_set_hash_input_evidence_is_exact', 'test_data_asset_set_hash_state', 'test_reference_graph_and_actual_c08_data_asset_set_hash']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2679']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_set_hash_state'))
        self.assertTrue(ledger['N2679']['deferred_exprs'])

    def test_all_c08_data_asset_set_hash_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_set_hash_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/DataAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2679']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_set_hash_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sound_asset_get_type_state('), state_text.index('static func source_data_asset_set_hash_state('))
        self.assertLess(state_text.index('static func source_data_asset_set_hash_state('), state_text.index('static func source_data_asset_set_path_state('))
        self.assertIn('static func source_data_asset_set_hash_state(value: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_set_hash(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetSetHashProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_SET_HASH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
