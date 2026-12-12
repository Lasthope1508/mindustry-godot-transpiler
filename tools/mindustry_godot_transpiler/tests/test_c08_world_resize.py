import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldResizeProof.gd'

PROOF_KEYS = ['same_dims_kept', 'width_change_resizes', 'height_change_resizes', 'buildings_cleared_first', 'fresh_grid_empty', 'removed_reported', 'negative_throws', 'input_not_mutated']

EXPECTED_EXPRS = ['    public Tiles resize(int width, int height){', '        clearBuildings();', '        if(tiles.width != width || tiles.height != height){', '            tiles = new Tiles(width, height);', '        return tiles;']

INPUT_SYMBOLS = ['source_world_resize_input.width', 'source_world_resize_input.height', 'source_world_resize_input.tiles', 'source_world_resize_result.tiles', 'source_world_resize_result.resized', 'source_world_resize_result.removed_builds', 'source_world_resize_result.throws']


class C08WorldResizeTests(unittest.TestCase):
    def test_c08_world_resize_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.resize(int, int)', ledger['N2730']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2730']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_resize_state', ledger['N2730']['godot_owner'])
        self.assertIn('/root/C08WorldResizeProof', ledger['N2730']['runtime_proof'])
        for name in ['test_c08_world_resize_registration', 'test_all_c08_world_resize_input_evidence_is_exact', 'test_world_resize_state', 'test_reference_graph_and_actual_c08_world_resize']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2730']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_resize_state'))
        self.assertTrue(ledger['N2730']['deferred_exprs'])

    def test_all_c08_world_resize_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_resize_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2730']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_resize_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_clear_buildings_state('), state_text.index('static func source_world_resize_state('))
        self.assertLess(state_text.index('static func source_world_resize_state('), state_text.index('static func source_world_get_quad_bounds_state('))
        self.assertIn('static func source_world_resize_state(width: int, height: int, tiles: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_resize(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldResizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_RESIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
