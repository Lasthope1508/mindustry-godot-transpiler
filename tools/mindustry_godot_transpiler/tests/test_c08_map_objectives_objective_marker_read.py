import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesObjectiveMarkerReadProof.gd'

PROOF_KEYS = ['read_fields_first', 'set_texture_second', 'texture_name_passthrough', 'marker_identity', 'absent_single_call', 'absent_texture_null', 'absent_marker_identity', 'calls_fresh']

EXPECTED_EXPRS = ['        public void read(Json json, JsonValue jsonData){', '            json.readFields(this, jsonData);', '            if(jsonData.has("textureName")) setTexture(jsonData.getString("textureName"));']

INPUT_SYMBOLS = ['source_map_objectives_objective_marker_read_state_input.marker', 'source_map_objectives_objective_marker_read_state_input.has_texture_name', 'source_map_objectives_objective_marker_read_state_input.texture_name', 'source_map_objectives_objective_marker_read_state_result.calls', 'source_map_objectives_objective_marker_read_state_result.marker', 'source_map_objectives_objective_marker_read_state_result.has_texture_name', 'source_map_objectives_objective_marker_read_state_result.texture_name']


class C08MapObjectivesObjectiveMarkerReadTests(unittest.TestCase):
    def test_c08_map_objectives_objective_marker_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.ObjectiveMarker.read(Json, JsonValue)', ledger['N2769']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2769']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_objective_marker_read_state', ledger['N2769']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesObjectiveMarkerReadProof', ledger['N2769']['runtime_proof'])
        for name in ['test_c08_map_objectives_objective_marker_read_registration', 'test_all_c08_map_objectives_objective_marker_read_input_evidence_is_exact', 'test_map_objectives_objective_marker_read_state', 'test_reference_graph_and_actual_c08_map_objectives_objective_marker_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2769']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_read_state'))
        self.assertTrue(ledger['N2769']['deferred_exprs'])

    def test_all_c08_map_objectives_objective_marker_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2769']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_objective_marker_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objectives_objective_marker_read_state(', state)
        self.assertLess(state.index("static func source_map_objectives_objective_marker_write_state("), state.index("static func source_map_objectives_objective_marker_read_state("))
        self.assertLess(state.index("static func source_map_objectives_objective_marker_read_state("), state.index("static func source_map_objectives_pos_marker_control_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_objective_marker_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesObjectiveMarkerReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_OBJECTIVE_MARKER_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
