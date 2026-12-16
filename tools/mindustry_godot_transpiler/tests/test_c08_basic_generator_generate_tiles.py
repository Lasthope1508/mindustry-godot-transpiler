import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorGenerateTilesProof.gd'

PROOF_KEYS = ['width_from_tiles', 'height_from_tiles', 'generate_op', 'ops_single', 'params_ignored', 'zero_dims', 'negative_dims_passthrough', 'fresh_ops']

EXPECTED_EXPRS = ['    public void generate(Tiles tiles, WorldParams params){', '        this.tiles = tiles;', '        this.width = tiles.width;', '        this.height = tiles.height;', '        generate();']

INPUT_SYMBOLS = ['source_basic_generator_generate_tiles_state_input.tiles_width', 'source_basic_generator_generate_tiles_state_input.tiles_height', 'source_basic_generator_generate_tiles_state_result.width', 'source_basic_generator_generate_tiles_state_result.height']


class C08BasicGeneratorGenerateTilesTests(unittest.TestCase):
    def test_c08_basic_generator_generate_tiles_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.generate(Tiles, WorldParams)', ledger['N2804']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2804']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_generate_tiles_state', ledger['N2804']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorGenerateTilesProof', ledger['N2804']['runtime_proof'])
        for name in ['test_c08_basic_generator_generate_tiles_registration', 'test_all_c08_basic_generator_generate_tiles_input_evidence_is_exact', 'test_basic_generator_generate_tiles_state', 'test_reference_graph_and_actual_c08_basic_generator_generate_tiles']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2804']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_generate_tiles_state'))
        self.assertTrue(ledger['N2804']['deferred_exprs'])

    def test_all_c08_basic_generator_generate_tiles_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_generate_tiles_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2804']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_generate_tiles_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_basic_generator_generate_tiles_state(', state)
        self.assertLess(state.index('static func source_tantros_planet_generator_add_weather_state('), state.index('static func source_basic_generator_generate_tiles_state('))
        self.assertLess(state.index('static func source_basic_generator_generate_tiles_state('), state.index('static func source_basic_generator_generate_empty_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_generate_tiles(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorGenerateTilesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_GENERATE_TILES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
