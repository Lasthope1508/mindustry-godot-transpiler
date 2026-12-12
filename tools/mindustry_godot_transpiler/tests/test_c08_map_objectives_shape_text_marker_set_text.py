import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesShapeTextMarkerSetTextProof.gd'

PROOF_KEYS = ['map_objectives_shape_text_marker_set_text_fetch_true', 'map_objectives_shape_text_marker_set_text_fetch_false', 'map_objectives_shape_text_marker_set_text_null_no_fetch', 'map_objectives_shape_text_marker_set_text_null_fetch', 'map_objectives_shape_text_marker_set_text_empty_text', 'map_objectives_shape_text_marker_set_text_no_fetch_ignores_precomputed', 'map_objectives_shape_text_marker_set_text_preserves_other_fields', 'map_objectives_shape_text_marker_set_text_input_untouched']

EXPECTED_EXPRS = ['        public void setText(String text, boolean fetch){', '            this.text = text;', '            if(fetch){', '                fetchedText = fetchText(this.text);', '            }else{', '                fetchedText = this.text;']

INPUT_SYMBOLS = ['source_map_objectives_shape_text_marker_set_text_input.marker', 'source_map_objectives_shape_text_marker_set_text_input.text', 'source_map_objectives_shape_text_marker_set_text_input.fetch', 'source_map_objectives_shape_text_marker_set_text_input.fetched_text', 'source_map_objectives_shape_text_marker_set_text_result.marker']


class C08MapObjectivesShapeTextMarkerSetTextTests(unittest.TestCase):
    def test_c08_map_objectives_shape_text_marker_set_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.ShapeTextMarker.setText(String, boolean)', ledger['N2721']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2721']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_shape_text_marker_set_text_state', ledger['N2721']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesShapeTextMarkerSetTextProof', ledger['N2721']['runtime_proof'])
        for name in ['test_c08_map_objectives_shape_text_marker_set_text_registration', 'test_all_c08_map_objectives_shape_text_marker_set_text_input_evidence_is_exact', 'test_map_objectives_shape_text_marker_set_text_state', 'test_reference_graph_and_actual_c08_map_objectives_shape_text_marker_set_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2721']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_shape_text_marker_set_text_state'))
        self.assertTrue(ledger['N2721']['deferred_exprs'])

    def test_all_c08_map_objectives_shape_text_marker_set_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_shape_text_marker_set_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2721']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_shape_text_marker_set_text_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_shape_text_marker_control_state('), state_text.index('static func source_map_objectives_shape_text_marker_set_text_state('))
        self.assertIn('static func source_map_objectives_shape_text_marker_set_text_state(marker: Dictionary, text: Variant, fetch: bool, fetched_text: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_shape_text_marker_set_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesShapeTextMarkerSetTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_SHAPE_TEXT_MARKER_SET_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
