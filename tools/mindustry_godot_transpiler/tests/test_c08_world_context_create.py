import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldContextCreateProof.gd'

PROOF_KEYS = ['cc_stores_at_index', 'cc_tile_fields', 'cc_short_wrap_xy', 'cc_x_overflow_next_row', 'cc_oob_throws_not_stored', 'cc_negative_index_throws', 'cc_input_not_mutated', 'cc_return_same_tile']

EXPECTED_EXPRS = ['        public Tile create(int x, int y, int floorID, int overlayID, int wallID){', '            Tile tile = new Tile(x, y, floorID, overlayID, wallID);', '            tiles.set(x, y, tile);', '            return tile;']

INPUT_SYMBOLS = ['source_world_context_create_state_input.tiles', 'source_world_context_create_state_input.width', 'source_world_context_create_state_input.x', 'source_world_context_create_state_input.y', 'source_world_context_create_state_input.floor_id', 'source_world_context_create_state_input.overlay_id', 'source_world_context_create_state_input.wall_id', 'source_world_context_create_state_result.tiles', 'source_world_context_create_state_result.tile', 'source_world_context_create_state_result.index', 'source_world_context_create_state_result.throws', 'source_world_context_create_state_result.error']


class WorldContextCreateTests(unittest.TestCase):
    def test_c08_world_context_create_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.Context.create(int,int,int,int,int)', ledger['N2812']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2812']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_context_create_state', ledger['N2812']['godot_owner'])
        self.assertIn('/root/C08WorldContextCreateProof', ledger['N2812']['runtime_proof'])
        for name in ['test_c08_world_context_create_registration', 'test_all_c08_world_context_create_input_evidence_is_exact', 'test_world_context_create_state', 'test_reference_graph_and_actual_c08_world_context_create']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2812']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_context_create_state'))
        self.assertTrue(ledger['N2812']['deferred_exprs'])

    def test_all_c08_world_context_create_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_context_create_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2812']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_context_create_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_context_resize_state('), state_text.index('static func source_world_context_create_state('))
        self.assertLess(state_text.index('static func source_world_context_create_state('), state_text.index('static func source_world_context_is_generating_state('))
        self.assertIn('static func source_world_context_create_state(tiles: Array, width: int, x: int, y: int, floor_id: int, overlay_id: int, wall_id: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_context_create(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldContextCreateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_CONTEXT_CREATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
