import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsLoadMapProof.gd'

PROOF_KEYS = ['create_custom_flag', 'appended_last', 'sort_after_add', 'map_identity', 'null_name_throws', 'message_verbatim', 'list_untouched_on_throw', 'input_not_mutated']

EXPECTED_EXPRS = ['    private Map loadMap(Fi file, boolean custom) throws IOException{', '        Map map = MapIO.createMap(file, custom);', '        if(map.name() == null){', '            throw new IOException("Map name cannot be empty! File: " + file);', '        maps.add(map);', '        maps.sort();', '        return map;']

INPUT_SYMBOLS = ['source_maps_load_map_state_input.file', 'source_maps_load_map_state_input.custom', 'source_maps_load_map_state_input.created_map', 'source_maps_load_map_state_input.maps', 'source_maps_load_map_state_result.map', 'source_maps_load_map_state_result.maps', 'source_maps_load_map_state_result.ops', 'source_maps_load_map_state_result.thrown', 'source_maps_load_map_state_result.error']


class C08MapsLoadMapTests(unittest.TestCase):
    def test_c08_maps_load_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.loadMap(Fi, boolean)', ledger['N2784']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2784']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_load_map_state', ledger['N2784']['godot_owner'])
        self.assertIn('/root/C08MapsLoadMapProof', ledger['N2784']['runtime_proof'])
        for name in ['test_c08_maps_load_map_registration', 'test_all_c08_maps_load_map_input_evidence_is_exact', 'test_maps_load_map_state', 'test_reference_graph_and_actual_c08_maps_load_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2784']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_load_map_state'))
        self.assertTrue(ledger['N2784']['deferred_exprs'])

    def test_all_c08_maps_load_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_load_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2784']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_load_map_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_load_map_state(', state)
        self.assertLess(state.index('static func source_maps_find_file_state('), state.index('static func source_maps_load_map_state('))
        self.assertLess(state.index('static func source_maps_load_map_state('), state.index('static func source_maps_next_arrays_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_load_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsLoadMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_LOAD_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
