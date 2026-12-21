import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetRotationProof.gd'

PROOF_KEYS = ['tidal_lock_formula', 'tidal_no_wrap', 'tidal_offset_not_evaluated', 'offset_plus_time', 'remainder_wraps', 'negative_remainder_sign', 'zero_seconds_offset', 'orbit_not_evaluated_free']

EXPECTED_EXPRS = ['    public float getRotation(){', '        //tidally locked planets always face toward parents', '        if(tidalLock){', '            return -getOrbitAngle() + 90;', '        //random offset for more variability', '        float offset = Mathf.randomSeed(id+1, 360);', '        return (offset + universe.secondsf() / (rotateTime / 360f)) % 360f;']

INPUT_SYMBOLS = ['source_planet_get_rotation_state_input.tidal_lock', 'source_planet_get_rotation_state_input.orbit_angle', 'source_planet_get_rotation_state_input.offset', 'source_planet_get_rotation_state_input.seconds', 'source_planet_get_rotation_state_input.rotate_time', 'source_planet_get_rotation_state_result.rotation', 'source_planet_get_rotation_state_result.orbit_angle_evaluated', 'source_planet_get_rotation_state_result.offset_evaluated']


class C08PlanetGetRotationTests(unittest.TestCase):
    def test_c08_planet_get_rotation_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.getRotation()', ledger['N2871']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2871']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_get_rotation_state', ledger['N2871']['godot_owner'])
        self.assertIn('/root/C08PlanetGetRotationProof', ledger['N2871']['runtime_proof'])
        for name in ['test_c08_planet_get_rotation_registration', 'test_all_c08_planet_get_rotation_input_evidence_is_exact', 'test_planet_get_rotation_state', 'test_reference_graph_and_actual_c08_planet_get_rotation']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2871']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_rotation_state'))
        self.assertTrue(ledger['N2871']['deferred_exprs'])

    def test_all_c08_planet_get_rotation_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_rotation_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2871']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_rotation_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_get_rotation_state(', state)
        self.assertLess(state.index('static func source_planet_get_orbit_angle_state('), state.index('static func source_planet_get_rotation_state('))
        self.assertLess(state.index('static func source_planet_get_rotation_state('), state.index('static func source_planet_add_parent_offset_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_rotation(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetRotationProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_ROTATION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
