import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TantrosPlanetGeneratorGetBlockProof.gd'

PROOF_KEYS = ['arr_cell_redmat', 'col_index_height', 'height_scale_clamp', 'temp_row_zero', 'temp_ge_one_throws', 'negative_temp_row_clamp', 'ops_temp_coords_doubled', 'height_nan_col_zero']

EXPECTED_EXPRS = ['    Block getBlock(Vec3 position){', '        float height = rawHeight(position);', '        Tmp.v31.set(position);', '        position = Tmp.v33.set(position).scl(2f);', '        float temp = Simplex.noise3d(seed, 8, 0.6, 1f/2f, position.x, position.y + 99f, position.z);', '        height *= 1.2f;', '        height = Mathf.clamp(height);', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];']

INPUT_SYMBOLS = ['source_tantros_planet_generator_get_block_state_input.seed', 'source_tantros_planet_generator_get_block_state_input.position', 'source_tantros_planet_generator_get_block_state_input.raw_height', 'source_tantros_planet_generator_get_block_state_input.temp_noise', 'source_tantros_planet_generator_get_block_state_input.arr', 'source_tantros_planet_generator_get_block_state_result.block', 'source_tantros_planet_generator_get_block_state_result.row', 'source_tantros_planet_generator_get_block_state_result.col', 'source_tantros_planet_generator_get_block_state_result.height', 'source_tantros_planet_generator_get_block_state_result.temp', 'source_tantros_planet_generator_get_block_state_result.throws', 'source_tantros_planet_generator_get_block_state_result.ops']


class C08TantrosPlanetGeneratorGetBlockTests(unittest.TestCase):
    def test_c08_tantros_planet_generator_get_block_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TantrosPlanetGenerator.getBlock(Vec3)', ledger['N2806']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2806']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_tantros_planet_generator_get_block_state', ledger['N2806']['godot_owner'])
        self.assertIn('/root/C08TantrosPlanetGeneratorGetBlockProof', ledger['N2806']['runtime_proof'])
        for name in ['test_c08_tantros_planet_generator_get_block_registration', 'test_all_c08_tantros_planet_generator_get_block_input_evidence_is_exact', 'test_tantros_planet_generator_get_block_state', 'test_reference_graph_and_actual_c08_tantros_planet_generator_get_block']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2806']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_tantros_planet_generator_get_block_state'))
        self.assertTrue(ledger['N2806']['deferred_exprs'])

    def test_all_c08_tantros_planet_generator_get_block_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_tantros_planet_generator_get_block_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2806']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tantros_planet_generator_get_block_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_tantros_planet_generator_get_block_state(', state)
        self.assertLess(state.index('static func source_tantros_planet_generator_raw_height_state('), state.index('static func source_tantros_planet_generator_get_block_state('))
        self.assertLess(state.index('static func source_tantros_planet_generator_get_block_state('), state.index('static func source_basic_generator_generate_tiles_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tantros_planet_generator_get_block(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TantrosPlanetGeneratorGetBlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TANTROS_PLANET_GENERATOR_GET_BLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
