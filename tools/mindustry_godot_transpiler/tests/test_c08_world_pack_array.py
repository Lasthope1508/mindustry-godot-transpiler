import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PACK_ARRAY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldPackArrayProof.gd'

PROOF_KEYS = [
    'pack_array_origin_returns_zero',
    'pack_array_first_row_is_x',
    'pack_array_row_major_order',
    'pack_array_multiply_before_add',
    'pack_array_negative_coords_unclamped',
    'pack_array_width_input_scales',
    'pack_array_int32_boundary',
    'pack_array_returns_one_key_envelope',
]


class C08WorldPackArrayTests(unittest.TestCase):
    def test_c08_world_pack_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2557']['godot_owner'], 'SourceWorldState.source_world_pack_array_state')
        # World.packArray(int, int)
        # (World.java:178-180) is one pure
        # row-major index -- `return x + y *
        # tiles.width;` -- the flat index of tile
        # (x, y) in a map of width tiles.width.
        # tiles.width is the Tiles field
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
            ledger['N2557']['java_method'],
            'World.packArray(int, int)',
        )
        self.assertEqual(
            ledger['N2557']['source_symbols'],
            [
                'source_world_pack_array_state_input.x',
                'source_world_pack_array_state_input.y',
                'source_world_pack_array_state_input.tiles_width',
                'source_world_pack_array_state_result.index',
            ],
        )
        for name in ledger['N2557']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_pack_array_state'))
        self.assertEqual(ledger['N2557']['runtime_proof'], '/root/C08WorldPackArrayProof')
        self.assertEqual(
            ledger['N2557']['tests'],
            [
                'test_c08_world_pack_array_registration',
                'test_all_c08_world_pack_array_input_evidence_is_exact',
                'test_world_pack_array_state',
                'test_reference_graph_and_actual_c08_world_pack_array',
            ],
        )
        self.assertTrue(ledger['N2557']['deferred_exprs'])

    def test_all_c08_world_pack_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2557']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_pack_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in ledger['N2557']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_world_pack_array_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.packArray(int, int)
        # (World.java:178-180): a single row-major
        # index -- `return x + y * tiles.width;` --
        # with tiles.width as a precomputed int
        # input (Tiles.java:13). The second
        # function of SourceWorldState.gd, after
        # unconv (N2556) per Java order (170 < 178).
        self.assertIn('static func source_world_pack_array_state(x: int, y: int, tiles_width: int) -> Dictionary:', world_state)
        self.assertIn('return {"index": x + y * tiles_width}', world_state)
        self.assertLess(
            world_state.index('static func source_world_unconv_state('),
            world_state.index('static func source_world_pack_array_state('),
        )
        proof = PACK_ARRAY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_pack_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldPackArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_PACK_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
