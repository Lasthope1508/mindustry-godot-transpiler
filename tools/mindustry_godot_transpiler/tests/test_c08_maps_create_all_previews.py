import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsCreateAllPreviewsProof.gd'

PROOF_KEYS = ['create_all_post_op', 'create_all_list_unchanged_now', 'create_all_queued_order', 'create_all_clear_after_post', 'create_all_error_texture', 'create_all_empty', 'create_all_single', 'create_all_input_not_mutated']

EXPECTED_EXPRS = ['    private void createAllPreviews(){', '        Core.app.post(() -> {', '            for(Map map : previewList){', '                createNewPreview(map, e -> Core.app.post(() -> map.texture = Core.assets.get("sprites/error.png")));', '            previewList.clear();']

INPUT_SYMBOLS = ['source_maps_create_all_previews_state_input.preview_list', 'source_maps_create_all_previews_state_result.preview_list', 'source_maps_create_all_previews_state_result.queued', 'source_maps_create_all_previews_state_result.ops', 'source_maps_create_all_previews_state_result.clear_after_post', 'source_maps_create_all_previews_state_result.error_texture']


class C08MapsCreateAllPreviewsTests(unittest.TestCase):
    def test_c08_maps_create_all_previews_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.createAllPreviews()', ledger['N2763']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2763']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_create_all_previews_state', ledger['N2763']['godot_owner'])
        self.assertIn('/root/C08MapsCreateAllPreviewsProof', ledger['N2763']['runtime_proof'])
        for name in ['test_c08_maps_create_all_previews_registration', 'test_all_c08_maps_create_all_previews_input_evidence_is_exact', 'test_maps_create_all_previews_state', 'test_reference_graph_and_actual_c08_maps_create_all_previews']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2763']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_create_all_previews_state'))
        self.assertTrue(ledger['N2763']['deferred_exprs'])

    def test_all_c08_maps_create_all_previews_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_create_all_previews_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2763']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_create_all_previews_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_create_all_previews_state(preview_list: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_maps_create_all_previews_state("),
            state.index("static func source_maps_queue_new_preview_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_create_all_previews(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsCreateAllPreviewsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_CREATE_ALL_PREVIEWS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
