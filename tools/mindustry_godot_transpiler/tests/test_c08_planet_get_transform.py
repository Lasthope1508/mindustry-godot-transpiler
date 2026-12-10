import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetTransformProof.gd'

PROOF_KEYS = ['planet_get_transform_identity_at_origin', 'planet_get_transform_translation_only', 'planet_get_transform_rotation_90', 'planet_get_transform_rotation_180', 'planet_get_transform_rotation_270', 'planet_get_transform_rotation_45', 'planet_get_transform_translation_and_rotation', 'planet_get_transform_negative_rotation']

EXPECTED_EXPRS = ['    public Mat3D getTransform(Mat3D mat){', '        return mat.setToTranslation(position).rotate(Vec3.Y, getRotation());', 'public class Planet extends UnlockableContent{']

INPUT_SYMBOLS = ['source_planet_get_transform_input.position', 'source_planet_get_transform_input.rotation', 'source_planet_get_transform_result.transform']


class C08PlanetGetTransformTests(unittest.TestCase):
    def test_c08_planet_get_transform_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.getTransform(Mat3D)', ledger['N2675']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2675']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_get_transform_state', ledger['N2675']['godot_owner'])
        self.assertIn('/root/C08PlanetGetTransformProof', ledger['N2675']['runtime_proof'])
        for name in ['test_c08_planet_get_transform_registration', 'test_all_c08_planet_get_transform_input_evidence_is_exact', 'test_planet_get_transform_state', 'test_reference_graph_and_actual_c08_planet_get_transform']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2675']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_transform_state'))
        self.assertTrue(ledger['N2675']['deferred_exprs'])

    def test_all_c08_planet_get_transform_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_transform_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2675']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_transform_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_get_world_position_state'), state_text.index('static func source_planet_get_transform_state'))
        self.assertLess(state_text.index('static func source_planet_get_transform_state'), state_text.index('static func source_planet_get_sector_state'))
        self.assertIn('static func source_planet_get_transform_state(position: Vector3, rotation: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_transform(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetTransformProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_TRANSFORM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
