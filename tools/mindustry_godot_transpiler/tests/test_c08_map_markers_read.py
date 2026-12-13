import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapMarkersReadProof.gd'

PROOF_KEYS = ['read_builds_map_and_all', 'read_assigns_array_index', 'read_clears_previous', 'read_empty_entries', 'read_duplicate_id_last_wins_map', 'read_duplicate_id_both_in_all', 'read_order_preserved', 'read_inputs_not_mutated']
EXPECTED_EXPRS = ['    public void read(DataInput stream) throws IOException{', '        all.clear();', '        map = JsonIO.readBytes(IntMap.class, ObjectiveMarker.class, (DataInputStream)stream);', '        for(var entry : map.entries()){', '            all.add(entry.value);', '            entry.value.arrayIndex = all.size - 1;']
SYMBOLS = ['source_map_markers_read_state_input.entries', 'source_map_markers_read_state_input.all', 'source_map_markers_read_state_input.map', 'source_map_markers_read_state_result.map', 'source_map_markers_read_state_result.all', 'source_map_markers_read_state_result.count']


class C08MapMarkersReadTests(unittest.TestCase):
    def test_c08_map_markers_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapMarkers.read(DataInput)', ledger['N2740']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2740']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_markers_read_state', ledger['N2740']['godot_owner'])
        self.assertIn('/root/C08MapMarkersReadProof', ledger['N2740']['runtime_proof'])
        for name in ['test_c08_map_markers_read_registration', 'test_all_c08_map_markers_read_input_evidence_is_exact', 'test_map_markers_read_state', 'test_reference_graph_and_actual_c08_map_markers_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2740']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_read_state'))
        self.assertTrue(ledger['N2740']['deferred_exprs'])

    def test_all_c08_map_markers_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapMarkers.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2740']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_markers_read_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_markers_read_state(', state)
        self.assertLess(state.index('static func source_map_markers_write_state('), state.index('static func source_map_markers_read_state('))
        self.assertLess(state.index('static func source_map_markers_read_state('), state.index('static func source_map_markers_iterator_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_markers_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapMarkersReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_MARKERS_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
