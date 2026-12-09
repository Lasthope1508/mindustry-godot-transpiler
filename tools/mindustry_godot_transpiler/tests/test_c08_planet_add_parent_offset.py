import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetAddParentOffsetProof.gd'

PROOF_KEYS = ['add_parent_offset_no_parent', 'add_parent_offset_zero_radius', 'add_parent_offset_angle_0', 'add_parent_offset_angle_180', 'add_parent_offset_preserves_y', 'add_parent_offset_returns_one_key_envelope', 'add_parent_offset_deterministic', 'add_parent_offset_stateless_across_calls']

EXPECTED_EXPRS = ['    public Vec3 addParentOffset(Vec3 in){', '        //planets with no parents are at the center, so they appear at 0,0', '        if(parent == null || Mathf.zero(orbitRadius)){', '            return in;', '        float angle = getOrbitAngle();', '        return in.add(Angles.trnsx(angle, orbitRadius), 0, Angles.trnsy(angle, orbitRadius));', 'public class Planet extends UnlockableContent{']


class C08PlanetAddParentOffsetTests(unittest.TestCase):
    def test_c08_planet_add_parent_offset_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.addParentOffset(Vec3)
        # (Planet.java:366-373) is one of the six
        # bundled planet/sector compute methods of
        # N2657 (batch C8-36 SLOT-B6, Tier B,
        # MIRROR). Frame: the live getOrbitAngle()
        # call is precomputed as orbit_angle (that
        # callee is blocked via the Net.client()
        # twin N804 -- never ported here); GD only
        # applies the arc Angles.trnsx/trnsy trig
        # (degrees, cos/sin) on the precomputed
        # orbit_radius. Mathf.zero is |x| <= 1e-6
        # (arc Mathf.java:522-523, FLOAT_ROUNDING_ERROR).
        self.assertIn(
            'Planet.addParentOffset(Vec3)',
            ledger['N2657']['java_method'],
        )
        for symbol_name in ['source_planet_add_parent_offset_state_input.in_vec', 'source_planet_add_parent_offset_state_input.parent_present', 'source_planet_add_parent_offset_state_input.orbit_radius', 'source_planet_add_parent_offset_state_input.orbit_angle', 'source_planet_add_parent_offset_state_result.offset']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2657']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_add_parent_offset_state',
            ledger['N2657']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetAddParentOffsetProof',
            ledger['N2657']['runtime_proof'],
        )
        for name in ['test_c08_planet_add_parent_offset_registration', 'test_all_c08_planet_add_parent_offset_input_evidence_is_exact', 'test_planet_add_parent_offset_state', 'test_reference_graph_and_actual_c08_planet_add_parent_offset']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2657']['tests'])
        for symbol_name in ['source_planet_add_parent_offset_state_input.in_vec', 'source_planet_add_parent_offset_state_input.parent_present', 'source_planet_add_parent_offset_state_input.orbit_radius', 'source_planet_add_parent_offset_state_input.orbit_angle', 'source_planet_add_parent_offset_state_result.offset']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_add_parent_offset_state'))
        self.assertTrue(ledger['N2657']['deferred_exprs'])

    def test_all_c08_planet_add_parent_offset_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_planet_add_parent_offset_state_input.in_vec', 'source_planet_add_parent_offset_state_input.parent_present', 'source_planet_add_parent_offset_state_input.orbit_radius', 'source_planet_add_parent_offset_state_input.orbit_angle', 'source_planet_add_parent_offset_state_result.offset']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_add_parent_offset_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2657']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_add_parent_offset_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.addParentOffset(Vec3)
        # (Planet.java:366-373): no parent or a
        # zero orbit radius returns the vector
        # unchanged; otherwise the parent offset is
        # added on x/z by arc Angles.trnsx/trnsy
        # (degrees). After getLightNormal (Java
        # 345) and before getWorldPosition (Java
        # 377) in Java order.
        for line in ['static func source_planet_add_parent_offset_state(in_vec: Vector3, parent_present: bool, orbit_radius: float, orbit_angle: float) -> Dictionary:', 'return {"offset": in_vec}', 'return {"offset": Vector3(in_vec.x + orbit_radius * cos(deg_to_rad(orbit_angle)), in_vec.y, in_vec.z + orbit_radius * sin(deg_to_rad(orbit_angle)))}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: addParentOffset sits after
        # getLightNormal and before getWorldPosition.
        self.assertLess(
            content_registry_state.index('static func source_planet_get_light_normal_state('),
            content_registry_state.index('static func source_planet_add_parent_offset_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_planet_add_parent_offset_state('),
            content_registry_state.index('static func source_planet_get_world_position_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_add_parent_offset(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetAddParentOffsetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_ADD_PARENT_OFFSET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
