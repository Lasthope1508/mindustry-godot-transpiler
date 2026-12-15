import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BlankPlanetGeneratorGenerateProof.gd'

PROOF_KEYS = ['blank_tiles_identity', 'blank_sector_identity', 'blank_seed_sum', 'blank_seed_offset_applies', 'blank_base_seed_applies', 'blank_fill_before_generate', 'blank_generate_params_identity', 'blank_ops_order']

EXPECTED_EXPRS = ['    public void generate(Tiles tiles, Sector sec, WorldParams params){', '        this.tiles = tiles;', '        this.sector = sec;', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', '        tiles.fill();', '        generate(tiles, params);']

INPUT_SYMBOLS = ['source_blank_planet_generator_generate_input.tiles', 'source_blank_planet_generator_generate_input.sector', 'source_blank_planet_generator_generate_input.params', 'source_blank_planet_generator_generate_input.sector_id', 'source_blank_planet_generator_generate_input.seed_offset', 'source_blank_planet_generator_generate_input.base_seed', 'source_blank_planet_generator_generate_result.tiles', 'source_blank_planet_generator_generate_result.sector', 'source_blank_planet_generator_generate_result.seed', 'source_blank_planet_generator_generate_result.ops']


class C08BlankPlanetGeneratorGenerateTests(unittest.TestCase):
    def test_c08_blank_planet_generator_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BlankPlanetGenerator.generate(Tiles, Sector, WorldParams)', ledger['N2785']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2785']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_blank_planet_generator_generate_state', ledger['N2785']['godot_owner'])
        self.assertIn('/root/C08BlankPlanetGeneratorGenerateProof', ledger['N2785']['runtime_proof'])
        for name in ['test_c08_blank_planet_generator_generate_registration', 'test_all_c08_blank_planet_generator_generate_input_evidence_is_exact', 'test_blank_planet_generator_generate_state', 'test_reference_graph_and_actual_c08_blank_planet_generator_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2785']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_blank_planet_generator_generate_state'))
        self.assertTrue(ledger['N2785']['deferred_exprs'])

    def test_all_c08_blank_planet_generator_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_blank_planet_generator_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BlankPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2785']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_blank_planet_generator_generate_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_base_generator_overlaps_state'), state_text.index('static func source_blank_planet_generator_generate_state'))
        self.assertIn('static func source_blank_planet_generator_generate_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_blank_planet_generator_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BlankPlanetGeneratorGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BLANK_PLANET_GENERATOR_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
