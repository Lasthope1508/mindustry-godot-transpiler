import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapMarkersAddProof.gd'

PROOF_KEYS = ['add_append_index', 'add_second_index', 'add_replace_keeps_index', 'add_replace_prev_unchanged', 'add_null_noop', 'add_same_marker_other_id', 'add_identity', 'add_replace_oob_error']

EXPECTED_EXPRS = ['public class MapMarkers implements Iterable<ObjectiveMarker>{', '    public void add(int id, ObjectiveMarker marker){', '        if(marker == null) return;', '        var prev = map.put(id, marker);', '        if(prev != null){', '            all.set(prev.arrayIndex, marker);', '            marker.arrayIndex = prev.arrayIndex;', '        }else{', '            all.add(marker);', '            marker.arrayIndex = all.size - 1;']

INPUT_SYMBOLS = ['source_map_markers_add_input.id', 'source_map_markers_add_input.marker', 'source_map_markers_add_input.map', 'source_map_markers_add_input.all', 'source_map_markers_add_result.map', 'source_map_markers_add_result.all', 'source_map_markers_add_result.marker', 'source_map_markers_add_result.error']


class C08MapMarkersAddTests(unittest.TestCase):
    def test_c08_map_markers_add_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapMarkers.add(int, ObjectiveMarker)', ledger['N2693']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2693']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_markers_add_state', ledger['N2693']['godot_owner'])
        self.assertIn('/root/C08MapMarkersAddProof', ledger['N2693']['runtime_proof'])
        for name in ['test_c08_map_markers_add_registration', 'test_all_c08_map_markers_add_input_evidence_is_exact', 'test_map_markers_add_state', 'test_reference_graph_and_actual_c08_map_markers_add']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2693']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_add_state'))
        self.assertTrue(ledger['N2693']['deferred_exprs'])

    def test_all_c08_map_markers_add_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_add_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapMarkers.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2693']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_markers_add_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_markers_add_state('), state_text.index('static func source_map_markers_remove_state('))
        self.assertIn('static func source_map_markers_add_state(id: int, marker: Variant, map: Dictionary, all: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_markers_add(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapMarkersAddProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_MARKERS_ADD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
