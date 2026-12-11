import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldPassableProof.gd'

PROOF_KEYS = ['passable_null_tile_false', 'passable_tile_passable_true', 'passable_tile_not_passable_false', 'passable_solid_irrelevant', 'passable_negative_coords_null_false', 'passable_result_bool_type', 'passable_one_key', 'passable_input_not_mutated']

EXPECTED_EXPRS = ['    public boolean passable(int x, int y){', '        Tile tile = tile(x, y);', '        return tile != null && tile.passable();', 'public class World{']

INPUT_SYMBOLS = ['source_world_passable_input.tiles', 'source_world_passable_input.x', 'source_world_passable_input.y', 'source_world_passable_result.passable']


class C08WorldPassableTests(unittest.TestCase):
    def test_c08_world_passable_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.passable(int, int)', ledger['N2702']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2702']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_passable_state', ledger['N2702']['godot_owner'])
        self.assertIn('/root/C08WorldPassableProof', ledger['N2702']['runtime_proof'])
        for name in ['test_c08_world_passable_registration', 'test_all_c08_world_passable_input_evidence_is_exact', 'test_world_passable_state', 'test_reference_graph_and_actual_c08_world_passable']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2702']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_passable_state'))
        self.assertTrue(ledger['N2702']['deferred_exprs'])

    def test_all_c08_world_passable_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_passable_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2702']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_passable_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_solid_state('), state_text.index('static func source_world_passable_state('))
        self.assertLess(state_text.index('static func source_world_passable_state('), state_text.index('static func source_world_wall_solid_state('))
        self.assertIn('static func source_world_passable_state(tiles: Dictionary, x: int, y: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_passable(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldPassableProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_PASSABLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
