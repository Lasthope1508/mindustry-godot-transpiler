import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_LIGHT_NORMAL_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetLightNormalProof.gd'

PROOF_KEYS = [
    'light_normal_unit_length',
    'light_normal_points_from_planet_to_sun',
    'light_normal_coincident_is_zero',
    'light_normal_returns_one_key_envelope',
    'light_normal_returns_vector3',
    'light_normal_deterministic',
    'light_normal_stateless_across_calls',
    'light_normal_result_has_light_normal_key',
]

EXPECTED_EXPRS = [
    '    public Vec3 getLightNormal(){',
    '        return Tmp.v31.set(solarSystem.position).sub(position).nor();',
    'public class Planet extends UnlockableContent{',
]

INPUT_SYMBOLS = [
    'source_planet_get_light_normal_state_input.solar_system_position',
    'source_planet_get_light_normal_state_input.position',
    'source_planet_get_light_normal_state_result.light_normal',
]


class C08PlanetGetLightNormalTests(unittest.TestCase):
    def test_c08_planet_get_light_normal_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.getLightNormal() (Planet.java:345-347) is
        # the second of the eight bundled methods of
        # N2608 (C8-26 SLOT-A3, Tier A -- the whole
        # Planet/Sector/UnitType leftovers bundle into
        # one slice number: same GD home, same frame;
        # N2608 ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public Vec3 getLightNormal(){
        #         return Tmp.v31.set(solarSystem.position).sub(position).nor();
        #     }
        # on `public class Planet extends
        # UnlockableContent` (Planet.java:31). Two
        # input symbols (solar_system_position, the
        # solar-system position, and position, the
        # planet position, Planet.java:47 -- both
        # precomputed Vec3s, never the live Planet)
        # + one result symbol (light_normal, the
        # normalized direction from the planet to
        # its solar system). Java returns an alias
        # of the static temp Tmp.v31; GD returns a
        # fresh Vector3 value (the C8-25 F20 design).
        # The N2608 ledger entry is shared by all
        # eight bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'Planet.getLightNormal()',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_get_light_normal_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGetLightNormalProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_get_light_normal_registration',
            'test_all_c08_planet_get_light_normal_input_evidence_is_exact',
            'test_planet_get_light_normal_state',
            'test_reference_graph_and_actual_c08_planet_get_light_normal',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_light_normal_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_planet_get_light_normal_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_light_normal_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_light_normal_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.getLightNormal() (Planet.java:345-347)
        # returns the normalized direction from the
        # planet position to its solar-system
        # position: the frame carries both positions
        # as precomputed Vector3s -- never the live
        # Planet. This slice ports ONLY
        # getLightNormal of the bundle here: it does
        # NOT touch getStartSector()
        # (Planet.java:287-289, the first N2608
        # method).
        self.assertIn('static func source_planet_get_light_normal_state(solar_system_position: Vector3, position: Vector3) -> Dictionary:', registry_state)
        self.assertIn('return {"light_normal": (solar_system_position - position).normalized()}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: getLightNormal (Java 345) sits
        # after isLandable (Java 333, N2586) and
        # before visible (Java 529, N2586) in the
        # Planet family.
        self.assertLess(
            registry_state.index('static func source_planet_is_landable_state('),
            registry_state.index('static func source_planet_get_light_normal_state('),
        )
        self.assertLess(
            registry_state.index('static func source_planet_get_light_normal_state('),
            registry_state.index('static func source_planet_visible_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the result is a unit vector
        # pointing from the planet to its solar
        # system, coincident positions give the zero
        # vector (nor() on zero is zero on both
        # sides), and repeated calls agree.
        proof = GET_LIGHT_NORMAL_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_light_normal(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetLightNormalProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_LIGHT_NORMAL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
