import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetSectorRayRadiusProof.gd'

PROOF_KEYS = ['planet_get_sector_ray_radius_nearest', 'planet_get_sector_ray_radius_miss_null', 'planet_get_sector_ray_radius_tie_last', 'planet_get_sector_ray_radius_empty_null', 'planet_get_sector_ray_radius_rotation', 'planet_get_sector_ray_radius_position_sub', 'planet_get_sector_ray_radius_zero_tile', 'planet_get_sector_ray_radius_has_sector_bool']

EXPECTED_EXPRS = ['    public @Nullable Sector getSector(Ray ray, float radius){', '        Vec3 vec = intersect(ray, radius);', '        if(vec == null) return null;', '        vec.sub(position).rotate(Vec3.Y, getRotation());', '        return sectors.min(t -> Tmp.v31.set(t.tile.v).setLength(radius).dst2(vec));']

INPUT_SYMBOLS = ['source_planet_get_sector_ray_radius_input.intersect', 'source_planet_get_sector_ray_radius_input.position', 'source_planet_get_sector_ray_radius_input.rotation', 'source_planet_get_sector_ray_radius_input.radius', 'source_planet_get_sector_ray_radius_input.sectors', 'source_planet_get_sector_ray_radius_result.sector', 'source_planet_get_sector_ray_radius_result.has_sector']


class C08PlanetGetSectorRayRadiusTests(unittest.TestCase):
    def test_c08_planet_get_sector_ray_radius_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.getSector(Ray, float)', ledger['N2724']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2724']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_get_sector_ray_radius_state', ledger['N2724']['godot_owner'])
        self.assertIn('/root/C08PlanetGetSectorRayRadiusProof', ledger['N2724']['runtime_proof'])
        for name in ['test_c08_planet_get_sector_ray_radius_registration', 'test_all_c08_planet_get_sector_ray_radius_input_evidence_is_exact', 'test_planet_get_sector_ray_radius_state', 'test_reference_graph_and_actual_c08_planet_get_sector_ray_radius']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2724']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_sector_ray_radius_state'))
        self.assertTrue(ledger['N2724']['deferred_exprs'])

    def test_all_c08_planet_get_sector_ray_radius_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_sector_ray_radius_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2724']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_sector_ray_radius_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_get_sector_ray_state('), state_text.index('static func source_planet_get_sector_ray_radius_state('))
        self.assertLess(state_text.index('static func source_planet_get_sector_ray_radius_state('), state_text.index('static func source_planet_remove_content_state('))
        self.assertIn('static func source_planet_get_sector_ray_radius_state(intersect: Variant, position: Vector3, rotation: float, radius: float, sectors: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_sector_ray_radius(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetSectorRayRadiusProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_SECTOR_RAY_RADIUS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
