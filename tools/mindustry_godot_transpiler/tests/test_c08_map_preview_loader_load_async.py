import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPreviewLoaderLoadAsyncProof.gd'

PROOF_KEYS = ['map_preview_loader_load_async_ok_ops', 'map_preview_loader_load_async_ok_not_queued', 'map_preview_loader_load_async_throw_ops', 'map_preview_loader_load_async_queued', 'map_preview_loader_load_async_no_delete', 'map_preview_loader_load_async_queue_last', 'map_preview_loader_load_async_error_ignored_on_success', 'map_preview_loader_load_async_sibling_not_file_name']

EXPECTED_EXPRS = ['    public void loadAsync(AssetManager manager, String fileName, Fi file, TextureParameter parameter){', '            super.loadAsync(manager, fileName, file.sibling(file.nameWithoutExtension()), parameter);', '        }catch(Exception e){', '            Log.err(e);', '            MapPreviewParameter param = (MapPreviewParameter)parameter;', '            Vars.maps.queueNewPreview(param.map);']

INPUT_SYMBOLS = ['source_map_preview_loader_load_async_state_input.manager', 'source_map_preview_loader_load_async_state_input.file_name', 'source_map_preview_loader_load_async_state_input.sibling_file', 'source_map_preview_loader_load_async_state_input.parameter', 'source_map_preview_loader_load_async_state_input.super_throws', 'source_map_preview_loader_load_async_state_input.error', 'source_map_preview_loader_load_async_state_input.param_map', 'source_map_preview_loader_load_async_state_result.ops', 'source_map_preview_loader_load_async_state_result.queued']


class C08MapPreviewLoaderLoadAsyncTests(unittest.TestCase):
    def test_c08_map_preview_loader_load_async_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapPreviewLoader.loadAsync(AssetManager, String, Fi, TextureParameter)', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceMapsState.source_map_preview_loader_load_async_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08MapPreviewLoaderLoadAsyncProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_map_preview_loader_load_async_registration', 'test_all_c08_map_preview_loader_load_async_input_evidence_is_exact', 'test_map_preview_loader_load_async_state', 'test_reference_graph_and_actual_c08_map_preview_loader_load_async']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_load_async_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_map_preview_loader_load_async_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_load_async_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/MapPreviewLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_preview_loader_load_async_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_preview_loader_load_async_state(manager: Variant, file_name: String, sibling_file: String, parameter: Variant, super_throws: bool, error: Variant, param_map: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_map_preview_loader_load_async_state("),
            state.index("static func source_map_preview_loader_load_sync_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_preview_loader_load_async(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPreviewLoaderLoadAsyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PREVIEW_LOADER_LOAD_ASYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
