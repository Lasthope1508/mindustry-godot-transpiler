import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsQueueNewPreviewProof.gd'

PROOF_KEYS = ['ops_post', 'list_unchanged', 'queued_identity', 'copy_not_same', 'empty_list', 'input_not_mutated', 'existing_kept', 'second_queue']
EXPECTED_EXPRS = ['    public void queueNewPreview(Map map){', '        Core.app.post(() -> previewList.add(map));']
SYMBOLS = ['source_maps_queue_new_preview_state_input.preview_list', 'source_maps_queue_new_preview_state_input.map', 'source_maps_queue_new_preview_state_result.preview_list', 'source_maps_queue_new_preview_state_result.queued', 'source_maps_queue_new_preview_state_result.ops']


class C08MapsQueueNewPreviewTests(unittest.TestCase):
    def test_c08_maps_queue_new_preview_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.queueNewPreview(Map)', ledger['N2744']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2744']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_queue_new_preview_state', ledger['N2744']['godot_owner'])
        self.assertIn('/root/C08MapsQueueNewPreviewProof', ledger['N2744']['runtime_proof'])
        for name in ['test_c08_maps_queue_new_preview_registration', 'test_all_c08_maps_queue_new_preview_input_evidence_is_exact', 'test_maps_queue_new_preview_state', 'test_reference_graph_and_actual_c08_maps_queue_new_preview']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2744']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_queue_new_preview_state'))
        self.assertTrue(ledger['N2744']['deferred_exprs'])

    def test_all_c08_maps_queue_new_preview_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_queue_new_preview_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2744']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_queue_new_preview_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_maps_queue_new_preview_state(', state)
        self.assertLess(state.index('static func source_maps_add_default_ores_state('), state.index('static func source_maps_queue_new_preview_state('))
        self.assertLess(state.index('static func source_maps_queue_new_preview_state('), state.index('static func source_maps_find_file_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_queue_new_preview(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsQueueNewPreviewProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_QUEUE_NEW_PREVIEW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
