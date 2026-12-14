import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavePreviewLoaderLoadAsyncProof.gd'

PROOF_KEYS = ['save_preview_loader_load_async_ok_ops', 'save_preview_loader_load_async_ok_not_deleted', 'save_preview_loader_load_async_throw_ops', 'save_preview_loader_load_async_deleted', 'save_preview_loader_load_async_super_first', 'save_preview_loader_load_async_delete_last', 'save_preview_loader_load_async_error_ignored_on_success', 'save_preview_loader_load_async_sibling_not_file_name']

EXPECTED_EXPRS = ['    public void loadAsync(AssetManager manager, String fileName, Fi file, TextureParameter parameter){', '            super.loadAsync(manager, fileName, file.sibling(file.nameWithoutExtension()), parameter);', '        }catch(Exception e){', '            e.printStackTrace();', '            file.sibling(file.nameWithoutExtension()).delete();']

INPUT_SYMBOLS = ['source_save_preview_loader_load_async_state_input.manager', 'source_save_preview_loader_load_async_state_input.file_name', 'source_save_preview_loader_load_async_state_input.sibling_file', 'source_save_preview_loader_load_async_state_input.parameter', 'source_save_preview_loader_load_async_state_input.super_throws', 'source_save_preview_loader_load_async_state_input.error', 'source_save_preview_loader_load_async_state_result.ops', 'source_save_preview_loader_load_async_state_result.deleted']


class C08SavePreviewLoaderLoadAsyncTests(unittest.TestCase):
    def test_c08_save_preview_loader_load_async_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SavePreviewLoader.loadAsync(AssetManager, String, Fi, TextureParameter)', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_preview_loader_load_async_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08SavePreviewLoaderLoadAsyncProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_save_preview_loader_load_async_registration', 'test_all_c08_save_preview_loader_load_async_input_evidence_is_exact', 'test_save_preview_loader_load_async_state', 'test_reference_graph_and_actual_c08_save_preview_loader_load_async']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_preview_loader_load_async_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_save_preview_loader_load_async_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_preview_loader_load_async_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SavePreviewLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_preview_loader_load_async_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_preview_loader_load_async_state(manager: Variant, file_name: String, sibling_file: String, parameter: Variant, super_throws: bool, error: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_save_version_get_meta_state("),
            state.index("static func source_save_preview_loader_load_async_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_preview_loader_load_async(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavePreviewLoaderLoadAsyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_PREVIEW_LOADER_LOAD_ASYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
