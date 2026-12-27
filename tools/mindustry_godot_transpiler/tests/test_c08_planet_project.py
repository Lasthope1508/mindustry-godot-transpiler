import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetProjectProof.gd'

PROOF_KEYS = ['project_scales_rotates_adds', 'negated_rotation_sign', 'zero_tile_v_stays_zero', 'sector_null_out_untouched', 'out_null_after_tile_read', 'cam_null_after_out_mutated', 'result_is_callee_result', 'already_at_length_unscaled']

EXPECTED_EXPRS = ['    public Vec3 project(Sector sector, Camera3D cam, Vec3 out){', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));']

INPUT_SYMBOLS = ['source_planet_project_state_input.sector_null', 'source_planet_project_state_input.tile_null', 'source_planet_project_state_input.tile_v', 'source_planet_project_state_input.out_null', 'source_planet_project_state_input.out_before', 'source_planet_project_state_input.outline_rad', 'source_planet_project_state_input.radius', 'source_planet_project_state_input.rotation', 'source_planet_project_state_input.position', 'source_planet_project_state_input.cam_null', 'source_planet_project_state_input.cam_project_result', 'source_planet_project_state_input.cam_project_throws', 'source_planet_project_state_result.out_after', 'source_planet_project_state_result.scaled_length', 'source_planet_project_state_result.result', 'source_planet_project_state_result.thrown_error', 'source_planet_project_state_result.thrown_stage']


class C08PlanetProjectTests(unittest.TestCase):
    def test_c08_planet_project_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.project(Sector,Camera3D,Vec3)', ledger['N2921']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2921']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_project_state', ledger['N2921']['godot_owner'])
        self.assertIn('/root/C08PlanetProjectProof', ledger['N2921']['runtime_proof'])
        for name in ['test_c08_planet_project_registration', 'test_all_c08_planet_project_input_evidence_is_exact', 'test_planet_project_state', 'test_reference_graph_and_actual_c08_planet_project']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2921']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_project_state'))
        self.assertTrue(ledger['N2921']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2921']['deferred_exprs']))

    def test_all_c08_planet_project_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_project_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2921']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_project_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_project_state(', state)
        self.assertLess(state.index('static func source_planet_look_at_state('), state.index('static func source_planet_project_state('))
        self.assertLess(state.index('static func source_planet_project_state('), state.index('static func source_planet_apply_rules_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_project(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetProjectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_PROJECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
