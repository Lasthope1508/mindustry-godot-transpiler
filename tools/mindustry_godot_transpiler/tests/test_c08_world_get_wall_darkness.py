import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldGetWallDarknessProof.gd'

PROOF_KEYS = ['wall_darkness_not_darkened_zero', 'wall_darkness_all_darkened_center_four', 'wall_darkness_all_darkened_corner_four', 'wall_darkness_open_at_distance_two_one', 'wall_darkness_open_adjacent_zero', 'wall_darkness_open_beyond_radius_four', 'wall_darkness_result_int_type', 'wall_darkness_one_key']

EXPECTED_EXPRS = ['    public byte getWallDarkness(Tile tile){', '        if(tile.isDarkened()){', '            int minDst = darkRadius + 1;', '                    if(tiles.in(cx, cy) && !rawTile(cx, cy).isDarkened()){', '                        minDst = Math.min(minDst, Math.abs(cx - tile.x) + Math.abs(cy - tile.y));', '            return (byte)Math.max((minDst - 1), 0);', '        return 0;', 'public class World{']

INPUT_SYMBOLS = ['source_world_get_wall_darkness_input.width', 'source_world_get_wall_darkness_input.height', 'source_world_get_wall_darkness_input.darkened', 'source_world_get_wall_darkness_input.x', 'source_world_get_wall_darkness_input.y', 'source_world_get_wall_darkness_input.is_darkened', 'source_world_get_wall_darkness_result.wall_darkness']


class C08WorldGetWallDarknessTests(unittest.TestCase):
    def test_c08_world_get_wall_darkness_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.getWallDarkness(Tile)', ledger['N2715']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2715']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_get_wall_darkness_state', ledger['N2715']['godot_owner'])
        self.assertIn('/root/C08WorldGetWallDarknessProof', ledger['N2715']['runtime_proof'])
        for name in ['test_c08_world_get_wall_darkness_registration', 'test_all_c08_world_get_wall_darkness_input_evidence_is_exact', 'test_world_get_wall_darkness_state', 'test_reference_graph_and_actual_c08_world_get_wall_darkness']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2715']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_get_wall_darkness_state'))
        self.assertTrue(ledger['N2715']['deferred_exprs'])

    def test_all_c08_world_get_wall_darkness_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_get_wall_darkness_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2715']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_get_wall_darkness_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_add_darkness_state('), state_text.index('static func source_world_get_wall_darkness_state('))
        self.assertLess(state_text.index('static func source_world_get_wall_darkness_state('), state_text.index('static func source_world_raycast_each_world_state('))
        self.assertIn('static func source_world_get_wall_darkness_state(width: int, height: int, darkened: Array, x: int, y: int, is_darkened: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_get_wall_darkness(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldGetWallDarknessProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_GET_WALL_DARKNESS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
