import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsCreateNewPreviewProof.gd'

PROOF_KEYS = ['generate_then_texture', 'submit_async_ops', 'write_png_before_cache', 'dispose_finally', 'png_throw_skips_cache', 'cache_throw_disposes', 'generate_fail_callback', 'fail_log_verbatim']

EXPECTED_EXPRS = ['    private void createNewPreview(Map map, Cons<Exception> failed){', '            Pixmap pix = MapIO.generatePreview(map);', '            map.texture = new Texture(pix);', '                    map.previewFile().writePng(pix);', '                    writeCache(map);', '                    pix.dispose();', '            failed.get(e);', '            Log.err("Failed to generate preview!", e);']

INPUT_SYMBOLS = ['source_maps_create_new_preview_state_input.map_name', 'source_maps_create_new_preview_state_input.generate_throws', 'source_maps_create_new_preview_state_result.ops', 'source_maps_create_new_preview_state_result.failed_called']


class C08MapsCreateNewPreviewTests(unittest.TestCase):
    def test_c08_maps_create_new_preview_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.createNewPreview(Map, Cons<Exception>)', ledger['N2803']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2803']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_create_new_preview_state', ledger['N2803']['godot_owner'])
        self.assertIn('/root/C08MapsCreateNewPreviewProof', ledger['N2803']['runtime_proof'])
        for name in ['test_c08_maps_create_new_preview_registration', 'test_all_c08_maps_create_new_preview_input_evidence_is_exact', 'test_maps_create_new_preview_state', 'test_reference_graph_and_actual_c08_maps_create_new_preview']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2803']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_create_new_preview_state'))
        self.assertTrue(ledger['N2803']['deferred_exprs'])

    def test_all_c08_maps_create_new_preview_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_create_new_preview_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2803']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_create_new_preview_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_create_new_preview_state(', state)
        self.assertLess(state.index('static func source_maps_queue_new_preview_state('), state.index('static func source_maps_create_new_preview_state('))
        self.assertLess(state.index('static func source_maps_create_new_preview_state('), state.index('static func source_maps_write_cache_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_create_new_preview(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsCreateNewPreviewProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_CREATE_NEW_PREVIEW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
