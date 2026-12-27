import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetDrawCloudsProof.gd'

PROOF_KEYS = ['cloud_mesh_null_no_op', 'cloud_mesh_null_args_still_no_op', 'render_forwards_args_in_order', 'null_args_forwarded_when_mesh_present', 'render_throws_after_forward', 'render_called_only_with_mesh', 'guard_asymmetry_vs_draw', 'null_mesh_render_throws_flag_no_op']

EXPECTED_EXPRS = ['    public void drawClouds(PlanetParams params, Mat3D projection, Mat3D transform){', '        if(cloudMesh != null){', '            cloudMesh.render(params, projection, transform);']

INPUT_SYMBOLS = ['source_planet_draw_clouds_state_input.cloud_mesh', 'source_planet_draw_clouds_state_input.params', 'source_planet_draw_clouds_state_input.projection', 'source_planet_draw_clouds_state_input.transform', 'source_planet_draw_clouds_state_input.render_throws', 'source_planet_draw_clouds_state_result.ops', 'source_planet_draw_clouds_state_result.render_called', 'source_planet_draw_clouds_state_result.thrown_error', 'source_planet_draw_clouds_state_result.thrown_stage']


class C08PlanetDrawCloudsTests(unittest.TestCase):
    def test_c08_planet_draw_clouds_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.drawClouds(PlanetParams,Mat3D,Mat3D)', ledger['N2924']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2924']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_clouds_state', ledger['N2924']['godot_owner'])
        self.assertIn('/root/C08PlanetDrawCloudsProof', ledger['N2924']['runtime_proof'])
        for name in ['test_c08_planet_draw_clouds_registration', 'test_all_c08_planet_draw_clouds_input_evidence_is_exact', 'test_planet_draw_clouds_state', 'test_reference_graph_and_actual_c08_planet_draw_clouds']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2924']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_clouds_state'))
        self.assertTrue(ledger['N2924']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2924']['deferred_exprs']))

    def test_all_c08_planet_draw_clouds_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_clouds_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2924']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_draw_clouds_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_draw_clouds_state(', state)
        self.assertLess(state.index('static func source_planet_draw_state('), state.index('static func source_planet_draw_clouds_state('))
        self.assertLess(state.index('static func source_planet_draw_clouds_state('), state.index('static func source_planet_fill_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_draw_clouds(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetDrawCloudsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_DRAW_CLOUDS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
