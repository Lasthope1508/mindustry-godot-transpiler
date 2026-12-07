import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_LIGHT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorGetLightProof.gd'

PROOF_KEYS = [
    'light_aligned_is_one',
    'light_opposite_is_zero',
    'light_rotation_90_degrees',
    'light_rotation_180_degrees',
    'light_zero_vectors_is_half',
    'light_returns_one_key_envelope',
    'light_returns_float_not_int',
    'light_result_has_light_key',
]

EXPECTED_EXPRS = [
    '    public float getLight(){',
    '        Vec3 normal = Tmp.v31.set(tile.v).rotate(Vec3.Y, -planet.getRotation()).nor();',
    '        Vec3 light = Tmp.v32.set(planet.solarSystem.position).sub(planet.position).nor();',
    '        return (normal.dot(light) + 1f) / 2f;',
    'public class Sector{',
]

INPUT_SYMBOLS = [
    'source_sector_get_light_state_input.tile_v',
    'source_sector_get_light_state_input.planet_rotation',
    'source_sector_get_light_state_input.solar_system_position',
    'source_sector_get_light_state_input.planet_position',
    'source_sector_get_light_state_result.light',
]


class C08SectorGetLightTests(unittest.TestCase):
    def test_c08_sector_get_light_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.getLight() (Sector.java:195-199) is
        # the third of the eight bundled methods of
        # N2608 (C8-26 SLOT-A3, Tier A -- the whole
        # Planet/Sector/UnitType leftovers bundle into
        # one slice number: same GD home, same frame;
        # N2608 ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public float getLight(){
        #         Vec3 normal = Tmp.v31.set(tile.v).rotate(Vec3.Y, -planet.getRotation()).nor();
        #         Vec3 light = Tmp.v32.set(planet.solarSystem.position).sub(planet.position).nor();
        #         //lightness in [0, 1]
        #         return (normal.dot(light) + 1f) / 2f;
        #     }
        # on `public class Sector` (Sector.java:23).
        # Four input symbols (tile_v, the tile
        # direction, Sector.java:29; planet_rotation,
        # the planet rotation PRECOMPUTED -- the body
        # calls the live planet.getRotation()
        # (universe time) and this slice does NOT
        # port it; solar_system_position and
        # planet_position, both precomputed Vec3s)
        # + one result symbol (light, the dot
        # product in [0, 1]). The N2608 ledger entry
        # is shared by all eight bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'Sector.getLight()',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_get_light_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorGetLightProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_get_light_registration',
            'test_all_c08_sector_get_light_input_evidence_is_exact',
            'test_sector_get_light_state',
            'test_reference_graph_and_actual_c08_sector_get_light',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_get_light_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_sector_get_light_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_get_light_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_get_light_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.getLight() (Sector.java:195-199)
        # returns the light dot product in [0, 1]:
        # the tile direction rotated by the planet
        # rotation, dotted with the direction from
        # the planet to its solar system, remapped
        # from [-1, 1] to [0, 1]. The frame carries
        # the tile vector, the precomputed planet
        # rotation, and both positions -- never the
        # live Sector or Planet. This slice ports
        # ONLY getLight of the bundle here: it does
        # NOT touch getSize() (Sector.java:203-205,
        # the fourth N2608 method) and does NOT port
        # Planet.getRotation() (live universe time).
        # TRAP (degrees, not radians): arc
        # Vec3.rotate(Vec3.Y, -r) takes DEGREES
        # (Vec3.java:432-437) and Planet.getRotation()
        # returns degrees (Planet.java:355-362), while
        # GDScript Vector3.rotated takes RADIANS --
        # the GD port converts with deg_to_rad, and
        # the proof pins a 90-degree rotation to
        # catch a radians mix-up.
        self.assertIn('static func source_sector_get_light_state(tile_v: Vector3, planet_rotation: float, solar_system_position: Vector3, planet_position: Vector3) -> Dictionary:', registry_state)
        self.assertIn('return {"light": (tile_v.rotated(Vector3.UP, deg_to_rad(-planet_rotation)).normalized().dot((solar_system_position - planet_position).normalized()) + 1.0) / 2.0}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: getLight (Java 195) sits after
        # hasSave (Java 186, N2604) and before
        # getSize (Java 203) in the Sector family.
        self.assertLess(
            registry_state.index('static func source_sector_has_save_state('),
            registry_state.index('static func source_sector_get_light_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_get_light_state('),
            registry_state.index('static func source_sector_get_size_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): aligned is 1, opposite is 0, a
        # 90-degree rotation moves the normal
        # exactly as degrees (not radians), and
        # zero vectors give the 0.5 midpoint.
        proof = GET_LIGHT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_get_light(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorGetLightProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_GET_LIGHT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
