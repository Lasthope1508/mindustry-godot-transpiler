import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererCameraShakeProof.gd'

PROOF_KEYS = ['intensity_raised', 'time_raised', 'reduction_recomputed', 'intensity_clamped_100', 'negative_intensity_clamped_0', 'weaker_shake_keeps_fields', 'zero_time_inf_reduction', 'three_keys']

EXPECTED_EXPRS = ['public class Renderer implements ApplicationListener{', '    public void shake(float intensity, float duration){', '        shakeIntensity = Math.max(shakeIntensity, Mathf.clamp(intensity, 0, 100));', '        shakeTime = Math.max(shakeTime, duration);', '        shakeReduction = shakeIntensity / shakeTime;']

INPUT_SYMBOLS = ['source_renderer_camera_shake_input.shake_intensity', 'source_renderer_camera_shake_input.shake_time', 'source_renderer_camera_shake_input.intensity', 'source_renderer_camera_shake_input.duration', 'source_renderer_camera_shake_result.shake_intensity', 'source_renderer_camera_shake_result.shake_time', 'source_renderer_camera_shake_result.shake_reduction']


class C08RendererCameraShakeTests(unittest.TestCase):
    def test_c08_renderer_camera_shake_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.shake(float, float)', ledger['N2700']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2700']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_camera_shake_state', ledger['N2700']['godot_owner'])
        self.assertIn('/root/C08RendererCameraShakeProof', ledger['N2700']['runtime_proof'])
        for name in ['test_c08_renderer_camera_shake_registration', 'test_all_c08_renderer_camera_shake_input_evidence_is_exact', 'test_renderer_camera_shake_state', 'test_reference_graph_and_actual_c08_renderer_camera_shake']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2700']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_camera_shake_state'))
        self.assertTrue(ledger['N2700']['deferred_exprs'])

    def test_all_c08_renderer_camera_shake_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_camera_shake_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2700']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_camera_shake_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_renderer_camera_shake_state(shake_intensity: float, shake_time: float, intensity: float, duration: float) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_renderer_camera_shake_state('), state_text.index('static func source_renderer_add_env_renderer_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_camera_shake(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererCameraShakeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_CAMERA_SHAKE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
