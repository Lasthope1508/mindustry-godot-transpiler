import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapMarkersRemoveProof.gd'

PROOF_KEYS = ['remove_middle_swaps_last', 'remove_only_swapped_fixed', 'remove_last_no_fix', 'remove_absent_noop', 'remove_only_element', 'remove_identity', 'remove_oob_error', 'remove_then_add_reuses']

EXPECTED_EXPRS = ['public class MapMarkers implements Iterable<ObjectiveMarker>{', '    public void remove(int id){', '        var prev = map.remove(id);', '        if(prev != null){', '            if(all.size > prev.arrayIndex + 1){ //there needs to be something above the index to replace it with', '                all.remove(prev.arrayIndex);', '                //update its index', '                all.get(prev.arrayIndex).arrayIndex = prev.arrayIndex;', '            }else{', '                //no sense updating the index of the replaced element when it was not replaced']

INPUT_SYMBOLS = ['source_map_markers_remove_input.id', 'source_map_markers_remove_input.map', 'source_map_markers_remove_input.all', 'source_map_markers_remove_result.map', 'source_map_markers_remove_result.all', 'source_map_markers_remove_result.error']


class C08MapMarkersRemoveTests(unittest.TestCase):
    def test_c08_map_markers_remove_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapMarkers.remove(int)', ledger['N2693']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2693']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_markers_remove_state', ledger['N2693']['godot_owner'])
        self.assertIn('/root/C08MapMarkersRemoveProof', ledger['N2693']['runtime_proof'])
        for name in ['test_c08_map_markers_remove_registration', 'test_all_c08_map_markers_remove_input_evidence_is_exact', 'test_map_markers_remove_state', 'test_reference_graph_and_actual_c08_map_markers_remove']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2693']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_remove_state'))
        self.assertTrue(ledger['N2693']['deferred_exprs'])

    def test_all_c08_map_markers_remove_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_remove_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapMarkers.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2693']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_markers_remove_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_markers_remove_state('), state_text.index('static func source_map_markers_get_state('))
        self.assertIn('static func source_map_markers_remove_state(id: int, map: Dictionary, all: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_markers_remove(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapMarkersRemoveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_MARKERS_REMOVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
