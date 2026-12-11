import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesShapeTextMarkerControlProof.gd'

PROOF_KEYS = ['map_objectives_shape_text_marker_control_font_size', 'map_objectives_shape_text_marker_control_text_height', 'map_objectives_shape_text_marker_control_align_int_cast', 'map_objectives_shape_text_marker_control_outline_flag', 'map_objectives_shape_text_marker_control_label_flags', 'map_objectives_shape_text_marker_control_color_from_double', 'map_objectives_shape_text_marker_control_shape_sides', 'map_objectives_shape_text_marker_control_super_pos']

EXPECTED_EXPRS = ['        public void control(LMarkerControl type, double p1, double p2, double p3){', '            super.control(type, p1, p2, p3);', '                    case fontSize -> fontSize = (float)p1;', '                    case textHeight -> textHeight = (float)p1;', '                    case textAlign -> textAlign = (int)p1;', '                    case lineAlign -> lineAlign = (int)p1;', '                    case outline -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagOutline, !Mathf.equal((float)p1, 0f));', '                    case labelFlags -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagBackground, !Mathf.equal((float)p1, 0f));', '                    case radius -> radius = (float)p1;', '                    case rotation -> rotation = (float)p1;', '                    case color -> color.fromDouble(p1);', '                    case shape -> sides = (int)p1;', '                    case labelFlags -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagOutline, !Mathf.equal((float)p2, 0f));']

INPUT_SYMBOLS = ['source_map_objectives_shape_text_marker_control_input.marker', 'source_map_objectives_shape_text_marker_control_input.type', 'source_map_objectives_shape_text_marker_control_input.p1', 'source_map_objectives_shape_text_marker_control_input.p2', 'source_map_objectives_shape_text_marker_control_input.p3', 'source_map_objectives_shape_text_marker_control_result.marker']


class C08MapObjectivesShapeTextMarkerControlTests(unittest.TestCase):
    def test_c08_map_objectives_shape_text_marker_control_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double)', ledger['N2707']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2707']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_shape_text_marker_control_state', ledger['N2707']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesShapeTextMarkerControlProof', ledger['N2707']['runtime_proof'])
        for name in ['test_c08_map_objectives_shape_text_marker_control_registration', 'test_all_c08_map_objectives_shape_text_marker_control_input_evidence_is_exact', 'test_map_objectives_shape_text_marker_control_state', 'test_reference_graph_and_actual_c08_map_objectives_shape_text_marker_control']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2707']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_shape_text_marker_control_state'))
        self.assertTrue(ledger['N2707']['deferred_exprs'])

    def test_all_c08_map_objectives_shape_text_marker_control_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_shape_text_marker_control_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2707']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_shape_text_marker_control_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_pos_marker_control_state('), state_text.index('static func source_map_objectives_shape_text_marker_control_state('))
        self.assertIn('static func source_map_objectives_shape_text_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_shape_text_marker_control(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesShapeTextMarkerControlProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_SHAPE_TEXT_MARKER_CONTROL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
