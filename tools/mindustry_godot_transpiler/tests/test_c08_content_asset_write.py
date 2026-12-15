import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetWriteProof.gd'

PROOF_KEYS = ['write_short_first', 'write_int_length', 'write_bytes_last', 'write_ops_order', 'write_utf8_multibyte', 'write_empty_data', 'write_byte_length', 'write_three_ops']

EXPECTED_EXPRS = ['public class ContentAsset extends DataAsset{', '        stream.writeShort(type.ordinal());', '        byte[] bytes = data.getBytes(Strings.utf8);', '        stream.writeInt(bytes.length);', '        stream.write(bytes);']

INPUT_SYMBOLS = ['source_content_asset_write_state_input.type_ordinal', 'source_content_asset_write_state_input.data', 'source_content_asset_write_state_result.ops', 'source_content_asset_write_state_result.byte_length']


class C08ContentAssetWriteTests(unittest.TestCase):
    def test_c08_content_asset_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentAsset.write(DataOutput)', ledger['N2790']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2790']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_content_asset_write_state', ledger['N2790']['godot_owner'])
        self.assertIn('/root/C08ContentAssetWriteProof', ledger['N2790']['runtime_proof'])
        for name in ['test_c08_content_asset_write_registration', 'test_all_c08_content_asset_write_input_evidence_is_exact', 'test_content_asset_write_state', 'test_reference_graph_and_actual_c08_content_asset_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2790']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_write_state'))
        self.assertTrue(ledger['N2790']['deferred_exprs'])

    def test_all_c08_content_asset_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2790']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_write_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_asset_read_state('), state_text.index('static func source_content_asset_write_state('))
        self.assertLess(state_text.index('static func source_content_asset_write_state('), state_text.index('static func source_image_asset_is_generated_state('))
        self.assertIn('static func source_content_asset_write_state(type_ordinal: int, data: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
