import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldToTileProof.gd'

PROOF_KEYS = ['zero', 'exact_half_up', 'below_half_down', 'negative_half_toward_plus_inf', 'negative_below_half', 'tile_center', 'tilesize_frame_input', 'large_coord']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_world_to_tile_state_input.coord', 'source_world_to_tile_state_input.tilesize', 'source_world_to_tile_state_result.tile']


class C08WorldToTileTests(unittest.TestCase):
    def test_c08_world_to_tile_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.toTile(float)', ledger['N2884']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2884']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_to_tile_state', ledger['N2884']['godot_owner'])
        self.assertIn('/root/C08WorldToTileProof', ledger['N2884']['runtime_proof'])
        for name in ['test_c08_world_to_tile_registration', 'test_all_c08_world_to_tile_input_evidence_is_exact', 'test_world_to_tile_state', 'test_reference_graph_and_actual_c08_world_to_tile']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2884']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWorldState.source_world_to_tile_state'))
        self.assertTrue(any('twin-register' in d and 'N918' in d for d in ledger['N2884']['deferred_exprs']))

    def test_all_c08_world_to_tile_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_to_tile_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2884']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_to_tile_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_world_to_tile_state(', state)
        self.assertLess(state.index('static func source_world_unconv_state('), state.index('static func source_world_to_tile_state('))
        self.assertLess(state.index('static func source_world_to_tile_state('), state.index('static func source_world_pack_array_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_to_tile(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldToTileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_TO_TILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
