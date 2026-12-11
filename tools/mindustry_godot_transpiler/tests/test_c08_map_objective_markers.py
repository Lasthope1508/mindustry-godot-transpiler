import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectiveMarkersProof.gd'

PROOF_KEYS = ['markers_assigns_markers', 'markers_returns_self_descriptor', 'markers_empty_markers', 'markers_order_preserved', 'markers_aliasing_same_array', 'markers_duplicate_markers_kept', 'markers_single_marker', 'markers_two_key_envelope']

EXPECTED_EXPRS = ['        public MapObjective markers(ObjectiveMarker... markers){', '            this.markers = markers;', '            return this;', '    public static abstract class MapObjective implements Serializable{']

INPUT_SYMBOLS = ['source_map_objective_markers_input.markers', 'source_map_objective_markers_input.self_descriptor', 'source_map_objective_markers_result.markers', 'source_map_objective_markers_result.objective']


class C08MapObjectiveMarkersTests(unittest.TestCase):
    def test_c08_map_objective_markers_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.MapObjective.markers(ObjectiveMarker...)', ledger['N2680']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2680']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_map_objective_markers_state', ledger['N2680']['godot_owner'])
        self.assertIn('/root/C08MapObjectiveMarkersProof', ledger['N2680']['runtime_proof'])
        for name in ['test_c08_map_objective_markers_registration', 'test_all_c08_map_objective_markers_input_evidence_is_exact', 'test_map_objective_markers_state', 'test_reference_graph_and_actual_c08_map_objective_markers']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2680']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_markers_state'))
        self.assertTrue(ledger['N2680']['deferred_exprs'])

    def test_all_c08_map_objective_markers_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_markers_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2680']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objective_markers_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_map_objective_flags_removed_state('), state_text.index('static func source_map_objectives_map_objective_markers_state('))
        self.assertLess(state_text.index('static func source_map_objectives_map_objective_markers_state('), state_text.index('static func source_map_objectives_map_objective_text_state('))
        self.assertIn('static func source_map_objectives_map_objective_markers_state(markers: Array, self_descriptor: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objective_markers(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectiveMarkersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVE_MARKERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
