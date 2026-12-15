import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetReadOverrideProof.gd'

PROOF_KEYS = ['read_override_assigns_type', 'read_override_sets_path', 'read_override_sets_name', 'read_override_reads_data', 'read_override_ops', 'read_override_error_keeps_old_data', 'read_override_error_keeps_type_path', 'read_override_backslash_name']

EXPECTED_EXPRS = ['public class ContentAsset extends DataAsset{', '    public void readOverride(String path, Fi file, ContentType type) throws IOException{', '        this.type = type;', '        setPath(path);', '        data = file.readString();']

INPUT_SYMBOLS = ['source_content_asset_read_override_state_input.path', 'source_content_asset_read_override_state_input.file', 'source_content_asset_read_override_state_input.type', 'source_content_asset_read_override_state_input.file_text', 'source_content_asset_read_override_state_input.old_data', 'source_content_asset_read_override_state_input.error', 'source_content_asset_read_override_state_result.type', 'source_content_asset_read_override_state_result.path', 'source_content_asset_read_override_state_result.name', 'source_content_asset_read_override_state_result.data', 'source_content_asset_read_override_state_result.ops', 'source_content_asset_read_override_state_result.error']


class C08ContentAssetReadOverrideTests(unittest.TestCase):
    def test_c08_content_asset_read_override_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentAsset.readOverride(String, Fi, ContentType)', ledger['N2790']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2790']['source_symbols'])
        self.assertIn('SourceDataAssetState.source_content_asset_read_override_state', ledger['N2790']['godot_owner'])
        self.assertIn('/root/C08ContentAssetReadOverrideProof', ledger['N2790']['runtime_proof'])
        for name in ['test_c08_content_asset_read_override_registration', 'test_all_c08_content_asset_read_override_input_evidence_is_exact', 'test_content_asset_read_override_state', 'test_reference_graph_and_actual_c08_content_asset_read_override']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2790']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_read_override_state'))
        self.assertTrue(ledger['N2790']['deferred_exprs'])

    def test_all_c08_content_asset_read_override_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_read_override_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2790']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_read_override_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_bundle_asset_get_type_state('), state_text.index('static func source_content_asset_read_override_state('))
        self.assertLess(state_text.index('static func source_content_asset_read_override_state('), state_text.index('static func source_content_asset_get_data_state('))
        self.assertIn('static func source_content_asset_read_override_state(path: String, file: Variant, type: String, file_text: String, old_data: String, error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_read_override(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetReadOverrideProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_READ_OVERRIDE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
