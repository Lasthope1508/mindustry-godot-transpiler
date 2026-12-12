import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesQuadMarkerSetPosProof.gd'

PROOF_KEYS = ['map_objectives_quad_marker_set_pos_vertex0', 'map_objectives_quad_marker_set_pos_vertex3', 'map_objectives_quad_marker_set_pos_index4_noop', 'map_objectives_quad_marker_set_pos_index_negative_noop', 'map_objectives_quad_marker_set_pos_nan_x_y_only', 'map_objectives_quad_marker_set_pos_nan_y_x_only', 'map_objectives_quad_marker_set_pos_fractional_tiles', 'map_objectives_quad_marker_set_pos_input_untouched']

EXPECTED_EXPRS = ['        private void setPos(int i, double x, double y){', '            if(i >= 0 && i < 4){', '                if(!Double.isNaN(x)) vertices[i * 6] = (float)x * tilesize;', '                if(!Double.isNaN(y)) vertices[i * 6 + 1] = (float)y * tilesize;']

INPUT_SYMBOLS = ['source_map_objectives_quad_marker_set_pos_input.marker', 'source_map_objectives_quad_marker_set_pos_input.i', 'source_map_objectives_quad_marker_set_pos_input.x', 'source_map_objectives_quad_marker_set_pos_input.y', 'source_map_objectives_quad_marker_set_pos_result.marker']


class C08MapObjectivesQuadMarkerSetPosTests(unittest.TestCase):
    def test_c08_map_objectives_quad_marker_set_pos_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.QuadMarker.setPos(int, double, double)', ledger['N2721']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2721']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_quad_marker_set_pos_state', ledger['N2721']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesQuadMarkerSetPosProof', ledger['N2721']['runtime_proof'])
        for name in ['test_c08_map_objectives_quad_marker_set_pos_registration', 'test_all_c08_map_objectives_quad_marker_set_pos_input_evidence_is_exact', 'test_map_objectives_quad_marker_set_pos_state', 'test_reference_graph_and_actual_c08_map_objectives_quad_marker_set_pos']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2721']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_quad_marker_set_pos_state'))
        self.assertTrue(ledger['N2721']['deferred_exprs'])

    def test_all_c08_map_objectives_quad_marker_set_pos_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_quad_marker_set_pos_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2721']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_quad_marker_set_pos_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_quad_marker_control_state('), state_text.index('static func source_map_objectives_quad_marker_set_pos_state('))
        self.assertIn('static func source_map_objectives_quad_marker_set_pos_state(marker: Dictionary, i: int, x: float, y: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_quad_marker_set_pos(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesQuadMarkerSetPosProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_QUAD_MARKER_SET_POS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
