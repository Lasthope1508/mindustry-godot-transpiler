import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetReadProof.gd'

PROOF_KEYS = ['read_resolves_type', 'read_decodes_utf8', 'read_ops_order', 'read_ops_lengths', 'read_oob_ordinal_errors', 'read_negative_ordinal_errors', 'read_negative_length_errors', 'read_empty_data']

EXPECTED_EXPRS = ['public class ContentAsset extends DataAsset{', '        type = ContentType.all[stream.readShort()];', '        int len = stream.readInt();', '        byte[] bytes = new byte[len];', '        stream.readFully(bytes);', '        data = new String(bytes, Strings.utf8);']

INPUT_SYMBOLS = ['source_content_asset_read_state_input.content_types', 'source_content_asset_read_state_input.type_ordinal', 'source_content_asset_read_state_input.length', 'source_content_asset_read_state_input.bytes', 'source_content_asset_read_state_result.type', 'source_content_asset_read_state_result.data', 'source_content_asset_read_state_result.ops', 'source_content_asset_read_state_result.error']


class C08ContentAssetReadTests(unittest.TestCase):
    def test_c08_content_asset_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentAsset.read(DataInput)', ledger['N2790']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2790']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_content_asset_read_state', ledger['N2790']['godot_owner'])
        self.assertIn('/root/C08ContentAssetReadProof', ledger['N2790']['runtime_proof'])
        for name in ['test_c08_content_asset_read_registration', 'test_all_c08_content_asset_read_input_evidence_is_exact', 'test_content_asset_read_state', 'test_reference_graph_and_actual_c08_content_asset_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2790']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_read_state'))
        self.assertTrue(ledger['N2790']['deferred_exprs'])

    def test_all_c08_content_asset_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2790']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_asset_get_type_state('), state_text.index('static func source_content_asset_read_state('))
        self.assertLess(state_text.index('static func source_content_asset_read_state('), state_text.index('static func source_image_asset_is_generated_state('))
        self.assertIn('static func source_content_asset_read_state(content_types: Array, type_ordinal: int, length: int, bytes: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
