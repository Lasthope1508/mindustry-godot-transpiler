import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetSectorRayProof.gd'

PROOF_KEYS = ['planet_get_sector_ray_hit', 'planet_get_sector_ray_radius', 'planet_get_sector_ray_ray_echo', 'planet_get_sector_ray_miss_null', 'planet_get_sector_ray_zero_sector', 'planet_get_sector_ray_result_keys', 'planet_get_sector_ray_radius_type', 'planet_get_sector_ray_deterministic']

EXPECTED_EXPRS = ['    public @Nullable Sector getSector(Ray ray){', '        return getSector(ray, radius);']

INPUT_SYMBOLS = ['source_planet_get_sector_ray_input.ray', 'source_planet_get_sector_ray_input.radius', 'source_planet_get_sector_ray_input.sector', 'source_planet_get_sector_ray_result.sector', 'source_planet_get_sector_ray_result.radius', 'source_planet_get_sector_ray_result.ray']


class C08PlanetGetSectorRayTests(unittest.TestCase):
    def test_c08_planet_get_sector_ray_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.getSector(Ray)', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_get_sector_ray_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08PlanetGetSectorRayProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_planet_get_sector_ray_registration', 'test_all_c08_planet_get_sector_ray_input_evidence_is_exact', 'test_planet_get_sector_ray_state', 'test_reference_graph_and_actual_c08_planet_get_sector_ray']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_sector_ray_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_planet_get_sector_ray_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_sector_ray_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_sector_ray_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_preset_state('), state_text.index('static func source_planet_get_sector_ray_state('))
        self.assertLess(state_text.index('static func source_planet_get_sector_ray_state('), state_text.index('static func source_planets_make_asteroid_state('))
        self.assertIn('static func source_planet_get_sector_ray_state(ray: Variant, radius: float, sector: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_sector_ray(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetSectorRayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_SECTOR_RAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
