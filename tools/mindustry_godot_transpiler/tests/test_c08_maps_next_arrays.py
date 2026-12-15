import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsNextArraysProof.gd'

PROOF_KEYS = ['flatten_order', 'prev_skipped', 'first_valid_wins', 'visited_order', 'size_one_prev_ok', 'pvp_filtered_survival', 'none_returns_null', 'independent_calls']

EXPECTED_EXPRS = ['        private static Map next(Gamemode mode, Map prev, Seq<Map>... mapArray){', '            Seq<Map> maps = Seq.withArrays((Object[])mapArray);', '            maps.shuffle();', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));']

INPUT_SYMBOLS = ['source_maps_next_arrays_state_input.mode', 'source_maps_next_arrays_state_input.prev', 'source_maps_next_arrays_state_input.map_arrays', 'source_maps_next_arrays_state_input.shuffled', 'source_maps_next_arrays_state_input.pvp_maps', 'source_maps_next_arrays_state_result.next', 'source_maps_next_arrays_state_result.flattened', 'source_maps_next_arrays_state_result.visited', 'source_maps_next_arrays_state_result.size']


class C08MapsNextArraysTests(unittest.TestCase):
    def test_c08_maps_next_arrays_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...)', ledger['N2784']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2784']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_next_arrays_state', ledger['N2784']['godot_owner'])
        self.assertIn('/root/C08MapsNextArraysProof', ledger['N2784']['runtime_proof'])
        for name in ['test_c08_maps_next_arrays_registration', 'test_all_c08_maps_next_arrays_input_evidence_is_exact', 'test_maps_next_arrays_state', 'test_reference_graph_and_actual_c08_maps_next_arrays']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2784']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_next_arrays_state'))
        self.assertTrue(ledger['N2784']['deferred_exprs'])

    def test_all_c08_maps_next_arrays_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_next_arrays_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2784']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_next_arrays_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_next_arrays_state(', state)
        self.assertLess(state.index('static func source_maps_load_map_state('), state.index('static func source_maps_next_arrays_state('))
        self.assertLess(state.index('static func source_maps_next_arrays_state('), state.index('static func source_maps_shuffle_mode_valid_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_next_arrays(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsNextArraysProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_NEXT_ARRAYS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
