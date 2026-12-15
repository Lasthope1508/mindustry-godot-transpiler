import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetReloadMeshAsyncProof.gd'

PROOF_KEYS = ['planet_reload_mesh_async_headless', 'planet_reload_mesh_async_disposes_old', 'planet_reload_mesh_async_null_mesh', 'planet_reload_mesh_async_identity', 'planet_reload_mesh_async_op_order', 'planet_reload_mesh_async_headless_keeps_null', 'planet_reload_mesh_async_new_mesh_null', 'planet_reload_mesh_async_submit_first']

EXPECTED_EXPRS = ['    public void reloadMeshAsync(){', '        if(headless) return;', '        mainExecutor.submit(() -> {', '            var newMesh = meshLoader.get();', '            Core.app.post(() -> {', '                if(mesh != null){', '                    mesh.dispose();', '                }', '                mesh = newMesh;', '            });', '        });', '    }']

INPUT_SYMBOLS = ['source_planet_reload_mesh_async_state_input.headless', 'source_planet_reload_mesh_async_state_input.mesh', 'source_planet_reload_mesh_async_state_input.new_mesh', 'source_planet_reload_mesh_async_state_result.mesh', 'source_planet_reload_mesh_async_state_result.ops']


class C08PlanetReloadMeshAsyncTests(unittest.TestCase):
    def test_c08_planet_reload_mesh_async_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.reloadMeshAsync()', ledger['N2800']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2800']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_reload_mesh_async_state', ledger['N2800']['godot_owner'])
        self.assertIn('/root/C08PlanetReloadMeshAsyncProof', ledger['N2800']['runtime_proof'])
        for name in ['test_c08_planet_reload_mesh_async_registration', 'test_all_c08_planet_reload_mesh_async_input_evidence_is_exact', 'test_planet_reload_mesh_async_state', 'test_reference_graph_and_actual_c08_planet_reload_mesh_async']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2800']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_reload_mesh_async_state'))
        self.assertTrue(ledger['N2800']['deferred_exprs'])

    def test_all_c08_planet_reload_mesh_async_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_reload_mesh_async_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2800']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_reload_mesh_async_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_reload_mesh_async_state(headless: bool, mesh: Variant, new_mesh: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_planet_reload_mesh_state('),
            state.index('static func source_planet_reload_mesh_async_state('),
        )
        self.assertLess(
            state.index('static func source_planet_reload_mesh_async_state('),
            state.index('static func source_planet_load_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_reload_mesh_async(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetReloadMeshAsyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_RELOAD_MESH_ASYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
