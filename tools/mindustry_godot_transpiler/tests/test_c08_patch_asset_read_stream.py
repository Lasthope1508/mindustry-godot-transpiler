import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PatchAssetReadStreamProof.gd'

PROOF_KEYS = ['stream_decodes_patch', 'stream_ops', 'stream_empty_patch', 'stream_negative_throws', 'stream_eof_throws', 'stream_slices_extra', 'stream_utf8_multibyte', 'stream_keeps_old_on_throw']

EXPECTED_EXPRS = ['        patch = new String(bytes, Strings.utf8);']

INPUT_SYMBOLS = ['source_patch_asset_read_stream_state_input.length', 'source_patch_asset_read_stream_state_input.bytes', 'source_patch_asset_read_stream_state_input.old_patch', 'source_patch_asset_read_stream_state_result.patch', 'source_patch_asset_read_stream_state_result.ops', 'source_patch_asset_read_stream_state_result.error']


class C08PatchAssetReadStreamTests(unittest.TestCase):
    def test_c08_patch_asset_read_stream_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PatchAsset.read(DataInput)', ledger['N2808']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2808']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_patch_asset_read_stream_state', ledger['N2808']['godot_owner'])
        self.assertIn('/root/C08PatchAssetReadStreamProof', ledger['N2808']['runtime_proof'])
        for name in ['test_c08_patch_asset_read_stream_registration', 'test_all_c08_patch_asset_read_stream_input_evidence_is_exact', 'test_patch_asset_read_stream_state', 'test_reference_graph_and_actual_c08_patch_asset_read_stream']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2808']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_patch_asset_read_stream_state'))
        self.assertTrue(ledger['N2808']['deferred_exprs'])

    def test_all_c08_patch_asset_read_stream_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_patch_asset_read_stream_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/PatchAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2808']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_patch_asset_read_stream_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_patch_asset_get_type_state('), state_text.index('static func source_patch_asset_read_stream_state('))
        self.assertLess(state_text.index('static func source_patch_asset_read_stream_state('), state_text.index('static func source_patch_asset_write_state('))
        self.assertIn('static func source_patch_asset_read_stream_state(length: int, bytes: Array, old_patch: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_patch_asset_read_stream(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PatchAssetReadStreamProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PATCH_ASSET_READ_STREAM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
