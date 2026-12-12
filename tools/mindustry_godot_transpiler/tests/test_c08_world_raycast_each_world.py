import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldRaycastEachWorldProof.gd'

PROOF_KEYS = ['raycast_each_world_delegates_visited_order', 'raycast_each_world_accept_stops_early', 'raycast_each_world_same_tile_single_visit', 'raycast_each_world_reverse_diagonal_order', 'raycast_each_world_steep_line_order', 'raycast_each_world_accept_at_start', 'raycast_each_world_visited_pairs_int_type', 'raycast_each_world_one_key']

EXPECTED_EXPRS = ['    public static void raycastEachWorld(float x0, float y0, float x1, float y1, Raycaster cons){', '        raycastEach(toTile(x0), toTile(y0), toTile(x1), toTile(y1), cons);', 'public class World{']

INPUT_SYMBOLS = ['source_world_raycast_each_world_input.tile_x0', 'source_world_raycast_each_world_input.tile_y0', 'source_world_raycast_each_world_input.tile_x1', 'source_world_raycast_each_world_input.tile_y1', 'source_world_raycast_each_world_input.accept', 'source_world_raycast_each_world_result.visited']


class C08WorldRaycastEachWorldTests(unittest.TestCase):
    def test_c08_world_raycast_each_world_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.raycastEachWorld(float, float, float, float, Raycaster)', ledger['N2715']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2715']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_raycast_each_world_state', ledger['N2715']['godot_owner'])
        self.assertIn('/root/C08WorldRaycastEachWorldProof', ledger['N2715']['runtime_proof'])
        for name in ['test_c08_world_raycast_each_world_registration', 'test_all_c08_world_raycast_each_world_input_evidence_is_exact', 'test_world_raycast_each_world_state', 'test_reference_graph_and_actual_c08_world_raycast_each_world']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2715']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_raycast_each_world_state'))
        self.assertTrue(ledger['N2715']['deferred_exprs'])

    def test_all_c08_world_raycast_each_world_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_raycast_each_world_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2715']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_raycast_each_world_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_get_wall_darkness_state('), state_text.index('static func source_world_raycast_each_world_state('))
        self.assertLess(state_text.index('static func source_world_raycast_each_world_state('), state_text.index('static func source_world_raycast_each_state('))
        self.assertIn('static func source_world_raycast_each_world_state(tile_x0: int, tile_y0: int, tile_x1: int, tile_y1: int, accept: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_raycast_each_world(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldRaycastEachWorldProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_RAYCAST_EACH_WORLD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
