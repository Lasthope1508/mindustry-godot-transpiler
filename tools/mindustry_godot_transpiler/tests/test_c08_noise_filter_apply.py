import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NoiseFilterApplyProof.gd'

PROOF_KEYS = ['noise_sets_both', 'noise_equal_threshold_keeps', 'noise_target_mismatch_keeps', 'noise_target_block_match', 'noise_floor_air_keeps_floor', 'noise_block_air_keeps_block', 'noise_synthetic_keeps_block', 'noise_in_block_air_keeps']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        float noise = noise(in.x, in.y + in.x * tilt, scl, 1f, octaves, falloff);', '        if(noise > threshold && (target == Blocks.air || in.floor == target || in.block == target)){', '            if(floor != Blocks.air) in.floor = floor;', '            if(block != Blocks.air && in.block != Blocks.air && !in.block.synthetic()) in.block = block;']

INPUT_SYMBOLS = ['source_noise_filter_apply_input.in_block', 'source_noise_filter_apply_input.in_floor', 'source_noise_filter_apply_input.in_overlay', 'source_noise_filter_apply_input.in_block_synthetic', 'source_noise_filter_apply_input.noise', 'source_noise_filter_apply_input.threshold', 'source_noise_filter_apply_input.target', 'source_noise_filter_apply_input.floor', 'source_noise_filter_apply_input.block', 'source_noise_filter_apply_result.block', 'source_noise_filter_apply_result.floor', 'source_noise_filter_apply_result.overlay']


class C08NoiseFilterApplyTests(unittest.TestCase):
    def test_c08_noise_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NoiseFilter.apply(GenerateInput)', ledger['N2748']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2748']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_noise_filter_apply_state', ledger['N2748']['godot_owner'])
        self.assertIn('/root/C08NoiseFilterApplyProof', ledger['N2748']['runtime_proof'])
        for name in ['test_c08_noise_filter_apply_registration', 'test_all_c08_noise_filter_apply_input_evidence_is_exact', 'test_noise_filter_apply_state', 'test_reference_graph_and_actual_c08_noise_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2748']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_noise_filter_apply_state'))
        self.assertTrue(ledger['N2748']['deferred_exprs'])

    def test_all_c08_noise_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_noise_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/NoiseFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2748']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_noise_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_ore_filter_apply_state'), state_text.index('static func source_noise_filter_apply_state'))
        self.assertLess(state_text.index('static func source_noise_filter_apply_state'), state_text.index('static func source_terrain_filter_apply_state'))
        self.assertIn('static func source_noise_filter_apply_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_noise_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NoiseFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NOISE_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
