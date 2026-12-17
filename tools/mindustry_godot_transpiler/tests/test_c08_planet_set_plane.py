import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetSetPlaneProof.gd'

PROOF_KEYS = ['planet_set_plane_origin_length', 'planet_set_plane_face_normalized', 'planet_set_plane_right_normalized', 'planet_set_plane_rotation_negated', 'planet_set_plane_length_offset', 'planet_set_plane_face_value', 'planet_set_plane_single_op', 'planet_set_plane_keys']

EXPECTED_EXPRS = ['    public void setPlane(Sector sector, PlaneBatch3D projector){', '        float rotation = -getRotation();', '        float length = 0.01f;', '        projector.setPlane(', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', '            sector.plane.project(Tmp.v32.set(sector.tile.v).add(Vec3.Y)).sub(sector.tile.v, radius).rotate(Vec3.Y, rotation).nor(),', '            Tmp.v31.set(Tmp.v32).rotate(Vec3.Y, -rotation).add(sector.tile.v).rotate(sector.tile.v, 90).sub(sector.tile.v).rotate(Vec3.Y, rotation).nor()']

INPUT_SYMBOLS = ['source_planet_set_plane_state_input.tile_v', 'source_planet_set_plane_state_input.outline_rad', 'source_planet_set_plane_state_input.radius', 'source_planet_set_plane_state_input.position', 'source_planet_set_plane_state_input.rotation', 'source_planet_set_plane_state_input.plane_projected', 'source_planet_set_plane_state_result.origin', 'source_planet_set_plane_state_result.face', 'source_planet_set_plane_state_result.right', 'source_planet_set_plane_state_result.ops', 'source_planet_set_plane_state_result.rotation']


class C08PlanetSetPlaneTests(unittest.TestCase):
    def test_c08_planet_set_plane_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.setPlane(Sector, PlaneBatch3D)', ledger['N2827']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2827']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_set_plane_state', ledger['N2827']['godot_owner'])
        self.assertIn('/root/C08PlanetSetPlaneProof', ledger['N2827']['runtime_proof'])
        for name in ['test_c08_planet_set_plane_registration', 'test_all_c08_planet_set_plane_input_evidence_is_exact', 'test_planet_set_plane_state', 'test_reference_graph_and_actual_c08_planet_set_plane']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2827']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_set_plane_state'))
        self.assertTrue(ledger['N2827']['deferred_exprs'])

    def test_all_c08_planet_set_plane_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_set_plane_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2827']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_set_plane_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_set_plane_state(tile_v: Vector3, outline_rad: float, radius: float, position: Vector3, rotation: float, plane_projected: Vector3) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_planet_render_sectors_state("),
            state.index("static func source_planet_set_plane_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_set_plane(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetSetPlaneProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_SET_PLANE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
