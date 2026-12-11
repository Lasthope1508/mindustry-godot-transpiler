import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetOrbitAngleProof.gd'

PROOF_KEYS = ['planet_get_orbit_angle_zero', 'planet_get_orbit_angle_offset_only', 'planet_get_orbit_angle_seconds_advance', 'planet_get_orbit_angle_wraps', 'planet_get_orbit_angle_exact_360', 'planet_get_orbit_angle_negative_offset', 'planet_get_orbit_angle_negative_seconds', 'planet_get_orbit_angle_fractional']

EXPECTED_EXPRS = ['    public float getOrbitAngle(){', '        return (orbitOffset + universe.secondsf() / (orbitTime / 360f)) % 360f;', 'public class Planet extends UnlockableContent{']

INPUT_SYMBOLS = ['source_planet_get_orbit_angle_input.orbit_offset', 'source_planet_get_orbit_angle_input.seconds', 'source_planet_get_orbit_angle_input.orbit_time', 'source_planet_get_orbit_angle_result.orbit_angle']


class C08PlanetGetOrbitAngleTests(unittest.TestCase):
    def test_c08_planet_get_orbit_angle_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.getOrbitAngle()', ledger['N2675']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2675']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_get_orbit_angle_state', ledger['N2675']['godot_owner'])
        self.assertIn('/root/C08PlanetGetOrbitAngleProof', ledger['N2675']['runtime_proof'])
        for name in ['test_c08_planet_get_orbit_angle_registration', 'test_all_c08_planet_get_orbit_angle_input_evidence_is_exact', 'test_planet_get_orbit_angle_state', 'test_reference_graph_and_actual_c08_planet_get_orbit_angle']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2675']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_orbit_angle_state'))
        self.assertTrue(ledger['N2675']['deferred_exprs'])

    def test_all_c08_planet_get_orbit_angle_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_orbit_angle_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2675']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_orbit_angle_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_get_light_normal_state'), state_text.index('static func source_planet_get_orbit_angle_state'))
        self.assertLess(state_text.index('static func source_planet_get_orbit_angle_state'), state_text.index('static func source_planet_add_parent_offset_state'))
        self.assertIn('static func source_planet_get_orbit_angle_state(orbit_offset: float, seconds: float, orbit_time: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_orbit_angle(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetOrbitAngleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_ORBIT_ANGLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
