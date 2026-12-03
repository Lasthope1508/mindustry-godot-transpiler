import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
HEIGHT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldHeightProof.gd'

PROOF_KEYS = [
    'height_zero_returns_zero',
    'height_small_map_returns_tiles',
    'height_large_map_returns_tiles',
    'height_is_tile_count_not_pixels',
    'height_different_inputs_differ',
    'height_negative_unclamped',
    'height_int32_boundary',
    'height_returns_one_key_envelope',
]


class C08WorldHeightTests(unittest.TestCase):
    def test_c08_world_height_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2578']['godot_owner'], 'SourceWorldState.source_world_height_state')
        # World.height() (World.java:94-96) is one
        # pure accessor -- `return tiles.height;`
        # -- the map height in tiles, not pixels.
        # tiles.height is the Tiles field
        # (Tiles.java:13, `public final int
        # width, height;`, reached via World.tiles
        # at World.java:33) and is passed in as a
        # precomputed int input, not hard-coded.
        # This method is CLEAN -- its body is
        # 0-hit in the ledger, no twin-register:
        # World.conv (World.java:165-167) is a twin
        # of N638/N1078/N2284/N2293 and World.toTile
        # (World.java:174-176) is a twin of
        # N918/N1401-N1404, neither is ported here.
        self.assertEqual(
            ledger['N2578']['java_method'],
            'World.height()',
        )
        self.assertEqual(
            ledger['N2578']['source_symbols'],
            [
                'source_world_height_state_input.tiles_height',
                'source_world_height_state_result.height',
            ],
        )
        for name in ledger['N2578']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_height_state'))
        self.assertEqual(ledger['N2578']['runtime_proof'], '/root/C08WorldHeightProof')
        self.assertEqual(
            ledger['N2578']['tests'],
            [
                'test_c08_world_height_registration',
                'test_all_c08_world_height_input_evidence_is_exact',
                'test_world_height_state',
                'test_reference_graph_and_actual_c08_world_height',
            ],
        )
        self.assertTrue(ledger['N2578']['deferred_exprs'])

    def test_all_c08_world_height_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2578']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_height_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in ledger['N2578']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_world_height_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.height() (World.java:94-96): a single
        # pure accessor -- `return tiles.height;` --
        # with tiles.height as a precomputed int
        # input (Tiles.java:13). After width() and
        # before unitWidth() per Java order
        # (90 < 94 < 98).
        self.assertIn('static func source_world_height_state(tiles_height: int) -> Dictionary:', world_state)
        self.assertIn('return {"height": tiles_height}', world_state)
        self.assertLess(
            world_state.index('static func source_world_width_state('),
            world_state.index('static func source_world_height_state('),
        )
        self.assertLess(
            world_state.index('static func source_world_height_state('),
            world_state.index('static func source_world_unit_width_state('),
        )
        proof = HEIGHT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_height(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldHeightProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_HEIGHT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
