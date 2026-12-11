import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetRemoveContentProof.gd'

PROOF_KEYS = ['planet_remove_content_child_removed', 'planet_remove_content_total_radius', 'planet_remove_content_disposed', 'planet_remove_content_no_parent', 'planet_remove_content_no_mesh', 'planet_remove_content_input_not_mutated', 'planet_remove_content_result_keys', 'planet_remove_content_deterministic']

EXPECTED_EXPRS = ['    public void removeContent(){', '        super.removeContent();', '        if(parent != null){', '            parent.children.remove(this);', '            parent.updateTotalRadius();', '            if(mesh != null) mesh.dispose();', '            if(cloudMesh != null) cloudMesh.dispose();']

INPUT_SYMBOLS = ['source_planet_remove_content_input.parent_present', 'source_planet_remove_content_input.parent_children', 'source_planet_remove_content_input.self_name', 'source_planet_remove_content_input.parent_radius', 'source_planet_remove_content_input.mesh_present', 'source_planet_remove_content_input.cloud_mesh_present', 'source_planet_remove_content_result.children', 'source_planet_remove_content_result.total_radius', 'source_planet_remove_content_result.mesh_disposed', 'source_planet_remove_content_result.cloud_mesh_disposed']


class C08PlanetRemoveContentTests(unittest.TestCase):
    def test_c08_planet_remove_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.removeContent()', ledger['N2704']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2704']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_remove_content_state', ledger['N2704']['godot_owner'])
        self.assertIn('/root/C08PlanetRemoveContentProof', ledger['N2704']['runtime_proof'])
        for name in ['test_c08_planet_remove_content_registration', 'test_all_c08_planet_remove_content_input_evidence_is_exact', 'test_planet_remove_content_state', 'test_reference_graph_and_actual_c08_planet_remove_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2704']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_remove_content_state'))
        self.assertTrue(ledger['N2704']['deferred_exprs'])

    def test_all_c08_planet_remove_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_remove_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2704']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_remove_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_get_sector_ray_state('), state_text.index('static func source_planet_remove_content_state('))
        self.assertLess(state_text.index('static func source_planet_remove_content_state('), state_text.index('static func source_planets_make_asteroid_state('))
        self.assertIn('static func source_planet_remove_content_state(parent_present: bool, parent_children: Array, self_name: String, parent_radius: float, mesh_present: bool, cloud_mesh_present: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_remove_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetRemoveContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_REMOVE_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
