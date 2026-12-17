import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorNoiseSclMagProof.gd'

PROOF_KEYS = ['noise_scl_mag_value', 'noise_scl_mag_ops', 'noise_scl_mag_octaves_falloff_one', 'noise_scl_mag_scl_mag_passthrough', 'noise_scl_mag_xy_f32', 'noise_scl_mag_value_f32', 'noise_scl_mag_negative', 'noise_scl_mag_keys']

EXPECTED_EXPRS = ['    protected float noise(float x, float y, double scl, double mag){', '        return noise(x, y, 1, 1, scl, mag);', '    }']

INPUT_SYMBOLS = ['source_basic_generator_noise_scl_mag_state_input.x', 'source_basic_generator_noise_scl_mag_state_input.y', 'source_basic_generator_noise_scl_mag_state_input.scl', 'source_basic_generator_noise_scl_mag_state_input.mag', 'source_basic_generator_noise_scl_mag_state_input.delegate_result', 'source_basic_generator_noise_scl_mag_state_result.value', 'source_basic_generator_noise_scl_mag_state_result.ops']


class C08BasicGeneratorNoiseSclMagTests(unittest.TestCase):
    def test_c08_basic_generator_noise_scl_mag_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.noise(float, float, double, double)', ledger['N2830']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2830']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_noise_scl_mag_state', ledger['N2830']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorNoiseSclMagProof', ledger['N2830']['runtime_proof'])
        for name in ['test_c08_basic_generator_noise_scl_mag_registration', 'test_all_c08_basic_generator_noise_scl_mag_input_evidence_is_exact', 'test_basic_generator_noise_scl_mag_state', 'test_reference_graph_and_actual_c08_basic_generator_noise_scl_mag']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2830']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_noise_scl_mag_state'))
        self.assertTrue(ledger['N2830']['deferred_exprs'])

    def test_all_c08_basic_generator_noise_scl_mag_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_noise_scl_mag_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2830']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_noise_scl_mag_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_basic_generator_noise_scl_mag_state(x: float, y: float, scl: float, mag: float, delegate_result: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_basic_generator_noise_scl_mag_state('),
            state.index('static func source_basic_generator_noise_octaves_scl_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_noise_scl_mag(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorNoiseSclMagProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_NOISE_SCL_MAG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
