import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesTextureMarkerControlProof.gd'

PROOF_KEYS = ['map_objectives_texture_marker_control_rotation', 'map_objectives_texture_marker_control_texture_size', 'map_objectives_texture_marker_control_texture_size_nan_p1', 'map_objectives_texture_marker_control_color', 'map_objectives_texture_marker_control_super_pos', 'map_objectives_texture_marker_control_nan_all_unchanged', 'map_objectives_texture_marker_control_unknown_type', 'map_objectives_texture_marker_control_input_untouched']

EXPECTED_EXPRS = ['        public void control(LMarkerControl type, double p1, double p2, double p3){', '            super.control(type, p1, p2, p3);', '                    case rotation -> rotation = (float)p1;', '                    case textureSize -> width = (float)p1 * tilesize;', '                    case color -> color.fromDouble(p1);', '                    case textureSize -> height = (float)p2 * tilesize;']

INPUT_SYMBOLS = ['source_map_objectives_texture_marker_control_input.marker', 'source_map_objectives_texture_marker_control_input.type', 'source_map_objectives_texture_marker_control_input.p1', 'source_map_objectives_texture_marker_control_input.p2', 'source_map_objectives_texture_marker_control_input.p3', 'source_map_objectives_texture_marker_control_result.marker']


class C08MapObjectivesTextureMarkerControlTests(unittest.TestCase):
    def test_c08_map_objectives_texture_marker_control_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.TextureMarker.control(LMarkerControl, double, double, double)', ledger['N2721']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2721']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_texture_marker_control_state', ledger['N2721']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesTextureMarkerControlProof', ledger['N2721']['runtime_proof'])
        for name in ['test_c08_map_objectives_texture_marker_control_registration', 'test_all_c08_map_objectives_texture_marker_control_input_evidence_is_exact', 'test_map_objectives_texture_marker_control_state', 'test_reference_graph_and_actual_c08_map_objectives_texture_marker_control']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2721']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_texture_marker_control_state'))
        self.assertTrue(ledger['N2721']['deferred_exprs'])

    def test_all_c08_map_objectives_texture_marker_control_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_texture_marker_control_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2721']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_texture_marker_control_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_line_marker_control_state('), state_text.index('static func source_map_objectives_texture_marker_control_state('))
        self.assertIn('static func source_map_objectives_texture_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_texture_marker_control(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesTextureMarkerControlProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_TEXTURE_MARKER_CONTROL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
