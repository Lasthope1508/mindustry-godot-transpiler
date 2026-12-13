import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TerrainFilterApplyProof.gd'

PROOF_KEYS = ['terrain_floor_always_set', 'terrain_floor_air_keeps', 'terrain_block_at_threshold', 'terrain_block_below_keeps', 'terrain_circle_term_pushes_over', 'terrain_center_no_boost', 'terrain_overlay_passthrough', 'terrain_result_keys']

EXPECTED_EXPRS = ['    public void apply(GenerateInput in){', '        float noise = noise(in.x, in.y + in.x * tilt, scl, magnitude, octaves, falloff) + Mathf.dst((float)in.x / in.width, (float)in.y / in.height, 0.5f, 0.5f) * circleScl;', '        if(floor != Blocks.air){', '            in.floor = floor;', '        if(noise >= threshold){', '            in.block = block;']

INPUT_SYMBOLS = ['source_terrain_filter_apply_input.in_block', 'source_terrain_filter_apply_input.in_floor', 'source_terrain_filter_apply_input.in_overlay', 'source_terrain_filter_apply_input.noise', 'source_terrain_filter_apply_input.in_x', 'source_terrain_filter_apply_input.in_y', 'source_terrain_filter_apply_input.width', 'source_terrain_filter_apply_input.height', 'source_terrain_filter_apply_input.circle_scl', 'source_terrain_filter_apply_input.threshold', 'source_terrain_filter_apply_input.floor', 'source_terrain_filter_apply_input.block', 'source_terrain_filter_apply_result.block', 'source_terrain_filter_apply_result.floor', 'source_terrain_filter_apply_result.overlay']


class C08TerrainFilterApplyTests(unittest.TestCase):
    def test_c08_terrain_filter_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TerrainFilter.apply(GenerateInput)', ledger['N2748']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2748']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_terrain_filter_apply_state', ledger['N2748']['godot_owner'])
        self.assertIn('/root/C08TerrainFilterApplyProof', ledger['N2748']['runtime_proof'])
        for name in ['test_c08_terrain_filter_apply_registration', 'test_all_c08_terrain_filter_apply_input_evidence_is_exact', 'test_terrain_filter_apply_state', 'test_reference_graph_and_actual_c08_terrain_filter_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2748']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_terrain_filter_apply_state'))
        self.assertTrue(ledger['N2748']['deferred_exprs'])

    def test_all_c08_terrain_filter_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_terrain_filter_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/TerrainFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2748']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_terrain_filter_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_noise_filter_apply_state'), state_text.index('static func source_terrain_filter_apply_state'))
        self.assertLess(state_text.index('static func source_terrain_filter_apply_state'), state_text.index('static func source_spawn_path_filter_apply_state'))
        self.assertIn('static func source_terrain_filter_apply_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_terrain_filter_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TerrainFilterApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TERRAIN_FILTER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
