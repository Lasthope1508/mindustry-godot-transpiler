import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesObjectiveMarkerWriteProof.gd'

PROOF_KEYS = ['omw_calls_write_fields', 'omw_marker_identity', 'omw_fields_keys', 'omw_empty_marker', 'omw_field_count', 'omw_input_not_mutated', 'omw_nested_value_identity', 'omw_single_field']
EXPECTED_EXPRS = ['        public void write(Json json){', '            json.writeFields(this);']
SYMBOLS = ['source_map_objectives_objective_marker_write_state_input.marker', 'source_map_objectives_objective_marker_write_state_result.calls', 'source_map_objectives_objective_marker_write_state_result.marker', 'source_map_objectives_objective_marker_write_state_result.fields', 'source_map_objectives_objective_marker_write_state_result.field_count']


class C08MapObjectivesObjectiveMarkerWriteTests(unittest.TestCase):
    def test_c08_map_objectives_objective_marker_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.ObjectiveMarker.write(Json)', ledger['N2741']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2741']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_objective_marker_write_state', ledger['N2741']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesObjectiveMarkerWriteProof', ledger['N2741']['runtime_proof'])
        for name in ['test_c08_map_objectives_objective_marker_write_registration', 'test_all_c08_map_objectives_objective_marker_write_input_evidence_is_exact', 'test_map_objectives_objective_marker_write_state', 'test_reference_graph_and_actual_c08_map_objectives_objective_marker_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2741']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_write_state'))
        self.assertTrue(ledger['N2741']['deferred_exprs'])

    def test_all_c08_map_objectives_objective_marker_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2741']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_objective_marker_write_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_objectives_objective_marker_write_state(', state)
        self.assertLess(state.index('static func source_map_objectives_objective_marker_fetch_text_state('), state.index('static func source_map_objectives_objective_marker_write_state('))
        self.assertLess(state.index('static func source_map_objectives_objective_marker_write_state('), state.index('static func source_map_objectives_pos_marker_control_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_objective_marker_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesObjectiveMarkerWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_OBJECTIVE_MARKER_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
