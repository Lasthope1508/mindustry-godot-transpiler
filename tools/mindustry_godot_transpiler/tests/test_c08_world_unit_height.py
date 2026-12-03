import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
UNIT_HEIGHT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldUnitHeightProof.gd'

PROOF_KEYS = [
    'unit_height_zero_returns_zero',
    'unit_height_small_map_returns_pixels',
    'unit_height_is_pixels_not_tiles',
    'unit_height_tilesize_not_hardcoded',
    'unit_height_different_inputs_differ',
    'unit_height_negative_unclamped',
    'unit_height_int32_boundary',
    'unit_height_returns_one_key_envelope',
]


class C08WorldUnitHeightTests(unittest.TestCase):
    def test_c08_world_unit_height_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2579']['godot_owner'], 'SourceWorldState.source_world_unit_height_state')
        # World.unitHeight() (World.java:102-104) is
        # a pure delegate into height() (N2578) --
        # `return height()*tilesize;` -- the map
        # height in pixels, not the tile count.
        # height() returns the tile count
        # (Tiles.height, Tiles.java:13, reached via
        # the World.tiles field at World.java:33)
        # and tilesize is the Vars constant
        # (Vars.java:135, `public static final int
        # tilesize = 8`, via `import static
        # mindustry.Vars.*` in World.java:28); both
        # are precomputed int inputs, not
        # hard-coded, and the multiplication is
        # int * int, returning an int. This method
        # is CLEAN -- its body is 0-hit in the
        # ledger, no twin-register: World.conv
        # (World.java:165-167) is a twin of
        # N638/N1078/N2284/N2293 and World.toTile
        # (World.java:174-176) is a twin of
        # N918/N1401-N1404, neither is ported
        # here. The registry key
        # `unit_update_bounds.world_unit_height`
        # exists but is only a call-site input of
        # `PortGame.source_unit_update_bounds_state`
        # (UnitComp.update() bounds), NOT a port
        # of this method.
        self.assertEqual(
            ledger['N2579']['java_method'],
            'World.unitHeight()',
        )
        self.assertEqual(
            ledger['N2579']['source_symbols'],
            [
                'source_world_unit_height_state_input.tiles_height',
                'source_world_unit_height_state_input.tilesize',
                'source_world_unit_height_state_result.unit_height',
            ],
        )
        for name in ledger['N2579']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_unit_height_state'))
        self.assertEqual(ledger['N2579']['runtime_proof'], '/root/C08WorldUnitHeightProof')
        self.assertEqual(
            ledger['N2579']['tests'],
            [
                'test_c08_world_unit_height_registration',
                'test_all_c08_world_unit_height_input_evidence_is_exact',
                'test_world_unit_height_state',
                'test_reference_graph_and_actual_c08_world_unit_height',
            ],
        )
        self.assertTrue(ledger['N2579']['deferred_exprs'])

    def test_all_c08_world_unit_height_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2579']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_unit_height_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in ledger['N2579']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_world_unit_height_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.unitHeight() (World.java:102-104):
        # a pure delegate into height() (N2578) --
        # the GD function calls
        # source_world_height_state and multiplies
        # by the precomputed int tilesize input
        # (Vars.java:135). After height() and
        # after unitWidth() per Java order
        # (94 < 98 < 102), before unconv (170).
        self.assertIn('static func source_world_unit_height_state(tiles_height: int, tilesize: int) -> Dictionary:', world_state)
        self.assertIn('source_world_height_state(tiles_height)["height"] * tilesize', world_state)
        self.assertLess(
            world_state.index('static func source_world_height_state('),
            world_state.index('static func source_world_unit_height_state('),
        )
        self.assertLess(
            world_state.index('static func source_world_unit_width_state('),
            world_state.index('static func source_world_unit_height_state('),
        )
        self.assertLess(
            world_state.index('static func source_world_unit_height_state('),
            world_state.index('static func source_world_unconv_state('),
        )
        proof = UNIT_HEIGHT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_unit_height(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldUnitHeightProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_UNIT_HEIGHT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
