import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetUpdateTotalRadiusProof.gd'

PROOF_KEYS = ['planet_update_total_radius_no_children', 'planet_update_total_radius_child_extends', 'planet_update_total_radius_child_inside', 'planet_update_total_radius_max_of_many', 'planet_update_total_radius_equal_bound', 'planet_update_total_radius_zero_radius', 'planet_update_total_radius_fractional', 'planet_update_total_radius_order_independent']

EXPECTED_EXPRS = ['    public void updateTotalRadius(){', '        totalRadius = radius;', '        for(Planet planet : children){', '            //max with highest outer bound planet', '            totalRadius = Math.max(totalRadius, planet.orbitRadius + planet.totalRadius);', 'public class Planet extends UnlockableContent{']

INPUT_SYMBOLS = ['source_planet_update_total_radius_input.radius', 'source_planet_update_total_radius_input.children', 'source_planet_update_total_radius_result.total_radius']


class C08PlanetUpdateTotalRadiusTests(unittest.TestCase):
    def test_c08_planet_update_total_radius_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.updateTotalRadius()', ledger['N2675']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2675']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_update_total_radius_state', ledger['N2675']['godot_owner'])
        self.assertIn('/root/C08PlanetUpdateTotalRadiusProof', ledger['N2675']['runtime_proof'])
        for name in ['test_c08_planet_update_total_radius_registration', 'test_all_c08_planet_update_total_radius_input_evidence_is_exact', 'test_planet_update_total_radius_state', 'test_reference_graph_and_actual_c08_planet_update_total_radius']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2675']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_update_total_radius_state'))
        self.assertTrue(ledger['N2675']['deferred_exprs'])

    def test_all_c08_planet_update_total_radius_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_update_total_radius_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2675']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_update_total_radius_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_is_landable_state'), state_text.index('static func source_planet_update_total_radius_state'))
        self.assertLess(state_text.index('static func source_planet_update_total_radius_state'), state_text.index('static func source_planet_get_light_normal_state'))
        self.assertIn('static func source_planet_update_total_radius_state(radius: float, children: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_update_total_radius(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetUpdateTotalRadiusProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_UPDATE_TOTAL_RADIUS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
