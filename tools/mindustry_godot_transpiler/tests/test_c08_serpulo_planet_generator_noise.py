import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorNoiseProof.gd'

PROOF_KEYS = ['value_mag_multiply', 'projected_scaled_5', 'inverse_scl', 'seed_passthrough', 'octaves_falloff_passthrough', 'project_op_xy', 'zero_mag', 'negative_noise_sign']

EXPECTED_EXPRS = ['    protected float noise(float x, float y, double octaves, double falloff, double scl, double mag){', '        Vec3 v = sector.rect.project(x, y).scl(5f);', '        return Simplex.noise3d(seed, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_noise_state_input.seed', 'source_serpulo_planet_generator_noise_state_input.x', 'source_serpulo_planet_generator_noise_state_input.y', 'source_serpulo_planet_generator_noise_state_input.octaves', 'source_serpulo_planet_generator_noise_state_input.scl', 'source_serpulo_planet_generator_noise_state_input.mag', 'source_serpulo_planet_generator_noise_state_input.projected', 'source_serpulo_planet_generator_noise_state_input.noise_result', 'source_serpulo_planet_generator_noise_state_result.value', 'source_serpulo_planet_generator_noise_state_result.ops']


class C08SerpuloPlanetGeneratorNoiseTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_noise_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.noise(float, float, double, double, double, double)', ledger['N2805']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2805']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_noise_state', ledger['N2805']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorNoiseProof', ledger['N2805']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_noise_registration', 'test_all_c08_serpulo_planet_generator_noise_input_evidence_is_exact', 'test_serpulo_planet_generator_noise_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_noise']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2805']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_noise_state'))
        self.assertTrue(ledger['N2805']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_noise_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_noise_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2805']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_noise_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_planet_generator_noise_state(', state)
        self.assertLess(state.index('static func source_serpulo_planet_generator_get_block_state('), state.index('static func source_serpulo_planet_generator_noise_state('))
        self.assertLess(state.index('static func source_serpulo_planet_generator_noise_state('), state.index('static func source_tantros_planet_generator_get_height_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_noise(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorNoiseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_NOISE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
