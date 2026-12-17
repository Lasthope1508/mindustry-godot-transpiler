import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateFilterNoiseXyProof.gd'

PROOF_KEYS = ['noise_xy_value', 'noise_xy_seed_plain', 'noise_xy_octaves_persistence', 'noise_xy_frequency', 'noise_xy_sample_plus10', 'noise_xy_fractional_sample', 'noise_xy_negative_sample', 'noise_xy_keys']

EXPECTED_EXPRS = ['    protected float noise(float x, float y, float scl, float mag, float octaves, float persistence){', '        return Simplex.noise2d(seed, octaves, persistence, 1f / scl, x + 10, y + 10) * mag;', '    }']

INPUT_SYMBOLS = ['source_generate_filter_noise_xy_state_input.seed', 'source_generate_filter_noise_xy_state_input.x', 'source_generate_filter_noise_xy_state_input.y', 'source_generate_filter_noise_xy_state_input.scl', 'source_generate_filter_noise_xy_state_input.mag', 'source_generate_filter_noise_xy_state_input.octaves', 'source_generate_filter_noise_xy_state_input.persistence', 'source_generate_filter_noise_xy_state_input.noise_value', 'source_generate_filter_noise_xy_state_result.value', 'source_generate_filter_noise_xy_state_result.effective_seed', 'source_generate_filter_noise_xy_state_result.frequency', 'source_generate_filter_noise_xy_state_result.sample_x', 'source_generate_filter_noise_xy_state_result.sample_y']


class C08GenerateFilterNoiseXyTests(unittest.TestCase):
    def test_c08_generate_filter_noise_xy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GenerateFilter.noise(float, float, float, float, float, float)', ledger['N2829']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2829']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_generate_filter_noise_xy_state', ledger['N2829']['godot_owner'])
        self.assertIn('/root/C08GenerateFilterNoiseXyProof', ledger['N2829']['runtime_proof'])
        for name in ['test_c08_generate_filter_noise_xy_registration', 'test_all_c08_generate_filter_noise_xy_input_evidence_is_exact', 'test_generate_filter_noise_xy_state', 'test_reference_graph_and_actual_c08_generate_filter_noise_xy']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2829']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_noise_xy_state'))
        self.assertTrue(ledger['N2829']['deferred_exprs'])

    def test_all_c08_generate_filter_noise_xy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_noise_xy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2829']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_filter_noise_xy_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_generate_filter_noise_xy_state(seed: int, x: float, y: float, scl: float, mag: float, octaves: float, persistence: float, noise_value: float) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_generate_filter_noise_input_octaves_state("),
            state.index("static func source_generate_filter_noise_xy_state("),
        )
        self.assertLess(
            state.index("static func source_generate_filter_noise_xy_state("),
            state.index("static func source_generate_filter_rnoise_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_filter_noise_xy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateFilterNoiseXyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_FILTER_NOISE_XY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
