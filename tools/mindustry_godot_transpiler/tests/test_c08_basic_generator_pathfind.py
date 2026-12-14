import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorPathfindProof.gd'

PROOF_KEYS = ['basic_generator_pathfind_astar_op', 'basic_generator_pathfind_coords_order', 'basic_generator_pathfind_heuristics_identity', 'basic_generator_pathfind_darkness_le_one', 'basic_generator_pathfind_darkness_boundary', 'basic_generator_pathfind_darkness_over', 'basic_generator_pathfind_result_identity', 'basic_generator_pathfind_input_not_mutated']

EXPECTED_EXPRS = ['    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);']

INPUT_SYMBOLS = ['source_basic_generator_pathfind_state_input.start_x', 'source_basic_generator_pathfind_state_input.start_y', 'source_basic_generator_pathfind_state_input.end_x', 'source_basic_generator_pathfind_state_input.end_y', 'source_basic_generator_pathfind_state_input.tile_heuristic', 'source_basic_generator_pathfind_state_input.distance_heuristic', 'source_basic_generator_pathfind_state_input.tiles', 'source_basic_generator_pathfind_state_input.astar_result', 'source_basic_generator_pathfind_state_result.ops', 'source_basic_generator_pathfind_state_result.path', 'source_basic_generator_pathfind_state_result.passable']


class C08BasicGeneratorPathfindTests(unittest.TestCase):
    def test_c08_basic_generator_pathfind_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic)', ledger['N2767']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2767']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_pathfind_state', ledger['N2767']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorPathfindProof', ledger['N2767']['runtime_proof'])
        for name in ['test_c08_basic_generator_pathfind_registration', 'test_all_c08_basic_generator_pathfind_input_evidence_is_exact', 'test_basic_generator_pathfind_state', 'test_reference_graph_and_actual_c08_basic_generator_pathfind']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2767']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_pathfind_state'))
        self.assertTrue(ledger['N2767']['deferred_exprs'])

    def test_all_c08_basic_generator_pathfind_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_pathfind_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2767']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_pathfind_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_basic_generator_pathfind_state(', state)
        self.assertLess(state.index("static func source_basic_generator_erase_state("), state.index("static func source_basic_generator_pathfind_state("))
        self.assertLess(state.index("static func source_basic_generator_pathfind_state("), state.index("static func source_basic_generator_trim_dark_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_pathfind(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorPathfindProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_PATHFIND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
