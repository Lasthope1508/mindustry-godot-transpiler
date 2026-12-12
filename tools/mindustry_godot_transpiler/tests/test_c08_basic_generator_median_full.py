import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorMedianFullProof.gd'

PROOF_KEYS = ['full_no_target_grid', 'full_target_only_matching', 'full_target_absent_unchanged', 'full_target_absent_radius0_no_throw', 'full_target_match_radius0_throws', 'full_percentile_one', 'full_input_unmutated', 'full_three_keys']

EXPECTED_EXPRS = ['    public void median(int radius, double percentile, @Nullable Block targetFloor){', '        short[] blocks = new short[tiles.width * tiles.height];', '            Geometry.circle(x, y, width, height, radius, (cx, cy) -> {', '            ints1.sort();', '            floors[x + y*width] = ints1.get(Mathf.clamp((int)(ints1.size * percentile), 0, ints1.size - 1));', '            if(targetFloor != null && floor != targetFloor) return;', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_median_full_input.width', 'source_basic_generator_median_full_input.height', 'source_basic_generator_median_full_input.floor_id', 'source_basic_generator_median_full_input.block_id', 'source_basic_generator_median_full_input.radius', 'source_basic_generator_median_full_input.percentile', 'source_basic_generator_median_full_input.has_target_floor', 'source_basic_generator_median_full_input.target_floor_id', 'source_basic_generator_median_full_result.floor_id', 'source_basic_generator_median_full_result.block_id', 'source_basic_generator_median_full_result.throws']


class C08BasicGeneratorMedianFullTests(unittest.TestCase):
    def test_c08_basic_generator_median_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.median(int, double, Block)', ledger['N2725']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2725']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_median_full_state', ledger['N2725']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorMedianFullProof', ledger['N2725']['runtime_proof'])
        for name in ['test_c08_basic_generator_median_full_registration', 'test_all_c08_basic_generator_median_full_input_evidence_is_exact', 'test_basic_generator_median_full_state', 'test_reference_graph_and_actual_c08_basic_generator_median_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2725']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_median_full_state'))
        self.assertTrue(ledger['N2725']['deferred_exprs'])

    def test_all_c08_basic_generator_median_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_median_full_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2725']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_median_full_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_median_percentile_state('), state_text.index('static func source_basic_generator_median_full_state('))
        self.assertLess(state_text.index('static func source_basic_generator_median_full_state('), state_text.index('static func source_basic_generator_cliffs_state('))
        self.assertIn('static func source_basic_generator_median_full_state(width: int, height: int, floor_id: Array, block_id: Array, radius: int, percentile: float, has_target_floor: bool, target_floor_id: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_median_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorMedianFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_MEDIAN_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
