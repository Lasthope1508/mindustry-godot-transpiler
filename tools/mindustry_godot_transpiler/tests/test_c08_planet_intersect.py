import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetIntersectProof.gd'

PROOF_KEYS = ['intersect_direct_hit', 'intersect_miss', 'intersect_behind_ray', 'intersect_tangent', 'intersect_origin_inside_sphere', 'intersect_returns_one_key_envelope', 'intersect_deterministic', 'intersect_stateless_across_calls']

EXPECTED_EXPRS = ['    public @Nullable Vec3 intersect(Ray ray, float radius){', '        boolean found = Intersector3D.intersectRaySphere(ray, position, radius, intersectResult);', '        if(!found) return null;', '        return intersectResult;', 'public class Planet extends UnlockableContent{']


class C08PlanetIntersectTests(unittest.TestCase):
    def test_c08_planet_intersect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.intersect(Ray, float)
        # (Planet.java:512-515) is one of the six
        # bundled planet/sector compute methods of
        # N2657 (batch C8-36 SLOT-B6, Tier B,
        # MIRROR). Frame: the ray origin/direction
        # (direction precomputed normalized, per
        # the arc doc), the sphere center
        # (position) and the radius; GD replicates
        # arc Intersector3D.intersectRaySphere
        # (extensions/g3d, arc/math/geom/
        # Intersector3D.java:123-136) exactly --
        # len < 0 is behind the ray, dst2 > r2
        # misses, hit = origin + direction *
        # (len - sqrt(r2 - dst2)). Nullable return
        # lives in the Dictionary envelope (the
        # N2653 validator rule).
        self.assertIn(
            'Planet.intersect(Ray, float)',
            ledger['N2657']['java_method'],
        )
        for symbol_name in ['source_planet_intersect_state_input.ray_origin', 'source_planet_intersect_state_input.ray_direction', 'source_planet_intersect_state_input.sphere_center', 'source_planet_intersect_state_input.radius', 'source_planet_intersect_state_result.hit']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2657']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_intersect_state',
            ledger['N2657']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetIntersectProof',
            ledger['N2657']['runtime_proof'],
        )
        for name in ['test_c08_planet_intersect_registration', 'test_all_c08_planet_intersect_input_evidence_is_exact', 'test_planet_intersect_state', 'test_reference_graph_and_actual_c08_planet_intersect']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2657']['tests'])
        for symbol_name in ['source_planet_intersect_state_input.ray_origin', 'source_planet_intersect_state_input.ray_direction', 'source_planet_intersect_state_input.sphere_center', 'source_planet_intersect_state_input.radius', 'source_planet_intersect_state_result.hit']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_intersect_state'))
        self.assertTrue(ledger['N2657']['deferred_exprs'])

    def test_all_c08_planet_intersect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_planet_intersect_state_input.ray_origin', 'source_planet_intersect_state_input.ray_direction', 'source_planet_intersect_state_input.sphere_center', 'source_planet_intersect_state_input.radius', 'source_planet_intersect_state_result.hit']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_intersect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2657']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_intersect_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.intersect(Ray, float)
        # (Planet.java:512-515): the arc
        # ray-sphere test -- behind the ray or a
        # miss returns null, otherwise the near
        # surface point. After getSector (Java
        # 504) and before visible (Java 529) in
        # Java order.
        for line in ['static func source_planet_intersect_state(ray_origin: Vector3, ray_direction: Vector3, sphere_center: Vector3, radius: float) -> Dictionary:', 'return {"hit": null}', 'return {"hit": ray_origin + ray_direction * (len - sqrt(r2 - dst2))}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: intersect sits after getSector
        # and before visible.
        self.assertLess(
            content_registry_state.index('static func source_planet_get_sector_state('),
            content_registry_state.index('static func source_planet_intersect_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_planet_intersect_state('),
            content_registry_state.index('static func source_planet_visible_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_intersect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetIntersectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_INTERSECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
