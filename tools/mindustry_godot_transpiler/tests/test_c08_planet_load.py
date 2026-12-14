import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetLoadProof.gd'

PROOF_KEYS = ['planet_load_super_first', 'planet_load_ops_order', 'planet_load_identities', 'planet_load_grid_kept_when_absent', 'planet_load_headless_only_super', 'planet_load_headless_keeps_all', 'planet_load_mesh_cloud_without_grid', 'planet_load_result_keys']

EXPECTED_EXPRS = ['        super.load();', '        if(!headless){', '            mesh = meshLoader.get();', '            cloudMesh = cloudMeshLoader.get();', '            if(grid != null) gridMesh = gridMeshLoader.get();']

INPUT_SYMBOLS = ['source_planet_load_state_input.headless', 'source_planet_load_state_input.grid_present', 'source_planet_load_state_input.mesh', 'source_planet_load_state_input.cloud_mesh', 'source_planet_load_state_input.grid_mesh', 'source_planet_load_state_input.loaded_mesh', 'source_planet_load_state_input.loaded_cloud_mesh', 'source_planet_load_state_input.loaded_grid_mesh', 'source_planet_load_state_result.mesh', 'source_planet_load_state_result.cloud_mesh', 'source_planet_load_state_result.grid_mesh', 'source_planet_load_state_result.ops']


class C08PlanetLoadTests(unittest.TestCase):
    def test_c08_planet_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.load()', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_load_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08PlanetLoadProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_planet_load_registration', 'test_all_c08_planet_load_input_evidence_is_exact', 'test_planet_load_state', 'test_reference_graph_and_actual_c08_planet_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_load_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_planet_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_load_state(headless: bool, grid_present: bool, mesh: Variant, cloud_mesh: Variant, grid_mesh: Variant, loaded_mesh: Variant, loaded_cloud_mesh: Variant, loaded_grid_mesh: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_planet_reload_mesh_state("),
            state.index("static func source_planet_load_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
