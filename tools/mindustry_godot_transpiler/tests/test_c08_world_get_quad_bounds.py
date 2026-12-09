import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
WORLD_GET_QUAD_BOUNDS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldGetQuadBoundsProof.gd'

PROOF_KEYS = [
    'quad_bounds_zero_bounds',
    'quad_bounds_negative_offset',
    'quad_bounds_four_values',
    'quad_bounds_all_floats',
    'quad_bounds_tilesize_scales',
    'quad_bounds_deterministic',
    'quad_bounds_fresh_array',
    'quad_bounds_result_has_key',
]

EXPECTED_EXPRS = [
    '    public Rect getQuadBounds(Rect in){',
    '        return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);',
    'public class World{',
]

INPUT_SYMBOLS = [
    'source_world_get_quad_bounds_state_input.tiles_width',
    'source_world_get_quad_bounds_state_input.tiles_height',
    'source_world_get_quad_bounds_state_input.tilesize',
    'source_world_get_quad_bounds_state_input.final_world_bounds',
    'source_world_get_quad_bounds_state_result.quad_bounds',
]


class C08WorldGetQuadBoundsTests(unittest.TestCase):
    def test_c08_world_get_quad_bounds_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # World.getQuadBounds(Rect) (World.java:240-242) is the third
        # of the six bundled methods of N2627 (C8-28 SLOT-B6,
        # Tier B -- Sector.name + Planet.getLastSector +
        # World.getQuadBounds + PayloadSeq.contains(Seq) +
        # ModMeta.getMinMajor + ModListing.toString):
        #     public Rect getQuadBounds(Rect in){
        #         return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);
        #     }
        # on `public class World` (World.java).
        # The N2627 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626).
        self.assertIn(
            'World.getQuadBounds(Rect)',
            ledger['N2627']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2627']['source_symbols'])
        self.assertIn(
            'SourceWorldState.source_world_get_quad_bounds_state',
            ledger['N2627']['godot_owner'],
        )
        self.assertIn(
            '/root/C08WorldGetQuadBoundsProof',
            ledger['N2627']['runtime_proof'],
        )
        for name in [
            'test_c08_world_get_quad_bounds_registration',
            'test_all_c08_world_get_quad_bounds_input_evidence_is_exact',
            'test_world_get_quad_bounds_state',
            'test_reference_graph_and_actual_c08_world_get_quad_bounds',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2627']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_get_quad_bounds_state'))
        self.assertTrue(ledger['N2627']['deferred_exprs'])

    def test_all_c08_world_get_quad_bounds_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_get_quad_bounds_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2627']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_get_quad_bounds_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.getQuadBounds(Rect) (World.java:240-242)
        #         return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);
        # The GD function returns a NEW 4-float Array [x, y, w, h]
        # -- Java mutates the `in` Rect, GD never mutates an input.
        self.assertIn('static func source_world_get_quad_bounds_state(tiles_width: int, tiles_height: int, tilesize: int, final_world_bounds: float) -> Dictionary:', world_state)
        self.assertIn('return {"quad_bounds": [-final_world_bounds, -final_world_bounds, tiles_width * tilesize + final_world_bounds * 2.0, tiles_height * tilesize + final_world_bounds * 2.0]}', world_state)
        # Placement: getQuadBounds (Java 240) sits after packArray
        # (Java 178) and before isGenerating (Java 248).
        self.assertLess(
            world_state.index('static func source_world_pack_array_state('),
            world_state.index('static func source_world_get_quad_bounds_state('),
        )
        self.assertLess(
            world_state.index('static func source_world_get_quad_bounds_state('),
            world_state.index('static func source_world_is_generating_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = WORLD_GET_QUAD_BOUNDS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_get_quad_bounds(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldGetQuadBoundsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_GET_QUAD_BOUNDS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
