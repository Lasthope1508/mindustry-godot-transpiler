import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldContextTileProof.gd'

PROOF_KEYS = ['world_context_tile_lookup', 'world_context_tile_identity', 'world_context_tile_first', 'world_context_tile_last', 'world_context_tile_null_slot', 'world_context_tile_past_end_throws', 'world_context_tile_negative_throws', 'world_context_tile_shape']

EXPECTED_EXPRS = ['        public Tile tile(int index){', '            return tiles.geti(index);']

INPUT_SYMBOLS = ['source_world_context_tile_input.tiles', 'source_world_context_tile_input.index', 'source_world_context_tile_result.tile', 'source_world_context_tile_result.throws']


class C08WorldContextTileTests(unittest.TestCase):
    def test_c08_world_context_tile_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.Context.tile(int)', ledger['N2737']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2737']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_context_tile_state', ledger['N2737']['godot_owner'])
        self.assertIn('/root/C08WorldContextTileProof', ledger['N2737']['runtime_proof'])
        for name in ['test_c08_world_context_tile_registration', 'test_all_c08_world_context_tile_input_evidence_is_exact', 'test_world_context_tile_state', 'test_reference_graph_and_actual_c08_world_context_tile']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2737']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_context_tile_state'))
        self.assertTrue(ledger['N2737']['deferred_exprs'])

    def test_all_c08_world_context_tile_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_context_tile_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2737']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_context_tile_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_make_sector_context_state('), state_text.index('static func source_world_context_tile_state('))
        self.assertLess(state_text.index('static func source_world_context_tile_state('), state_text.index('static func source_world_context_resize_state('))
        self.assertIn('static func source_world_context_tile_state(tiles: Array, index: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_context_tile(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldContextTileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_CONTEXT_TILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
