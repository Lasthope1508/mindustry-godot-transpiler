import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorNearAirProof.gd'

PROOF_KEYS = ['near_air_cardinal_air', 'near_air_diagonal_only', 'near_air_all_wall', 'near_air_missing_neighbours', 'near_air_center_air_only', 'near_air_empty_grid', 'near_air_bool_type', 'near_air_one_key']

EXPECTED_EXPRS = ['    public boolean nearAir(int x, int y){', '        for(Point2 p : Geometry.d4){', '            Tile other = tiles.get(x + p.x, y + p.y);', '            if(other != null && other.block() == Blocks.air){', '                return true;', '        return false;', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_near_air_input.tiles', 'source_basic_generator_near_air_input.x', 'source_basic_generator_near_air_input.y', 'source_basic_generator_near_air_input.air_block', 'source_basic_generator_near_air_result.near_air']


class C08BasicGeneratorNearAirTests(unittest.TestCase):
    def test_c08_basic_generator_near_air_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.nearAir(int, int)', ledger['N2689']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2689']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_near_air_state', ledger['N2689']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorNearAirProof', ledger['N2689']['runtime_proof'])
        for name in ['test_c08_basic_generator_near_air_registration', 'test_all_c08_basic_generator_near_air_input_evidence_is_exact', 'test_basic_generator_near_air_state', 'test_reference_graph_and_actual_c08_basic_generator_near_air']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2689']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_near_air_state'))
        self.assertTrue(ledger['N2689']['deferred_exprs'])

    def test_all_c08_basic_generator_near_air_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_near_air_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2689']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_near_air_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_near_wall_state('), state_text.index('static func source_basic_generator_near_air_state('))
        self.assertLess(state_text.index('static func source_basic_generator_near_air_state('), state_text.index('static func source_basic_generator_remove_wall_state('))
        self.assertIn('static func source_basic_generator_near_air_state(tiles: Dictionary, x: int, y: int, air_block: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_near_air(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorNearAirProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_NEAR_AIR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
