import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorGenerateTilesProof.gd'

PROOF_KEYS = ['assignment_order_and_seed_wrap', 'params_null_partial_assignment', 'tiles_null_partial_assignment', 'sec_null_after_width_height', 'row_order_reset_project_gentile_set', 'gen_tile_throw_partial_cells', 'zero_dims_final_generate_only', 'final_generate_throw_after_cells']

EXPECTED_EXPRS = ['        this.seed = params.seedOffset + baseSeed;', '        TileGen gen = new TileGen();', '        for(int y = 0; y < height; y++){', '                gen.reset();', '                Vec3 position = sector.rect.project(x / (float)tiles.width, y / (float)tiles.height);', '                genTile(position, gen);', '                tiles.set(x, y, new Tile(x, y, gen.floor, gen.overlay, gen.block));']

INPUT_SYMBOLS = ['source_planet_generator_generate_tiles_state_input.tiles_null', 'source_planet_generator_generate_tiles_state_input.tiles_token', 'source_planet_generator_generate_tiles_state_input.tiles_width', 'source_planet_generator_generate_tiles_state_input.tiles_height', 'source_planet_generator_generate_tiles_state_input.sec_null', 'source_planet_generator_generate_tiles_state_input.sec_token', 'source_planet_generator_generate_tiles_state_input.sec_id', 'source_planet_generator_generate_tiles_state_input.rect_null', 'source_planet_generator_generate_tiles_state_input.params_null', 'source_planet_generator_generate_tiles_state_input.params_seed_offset', 'source_planet_generator_generate_tiles_state_input.base_seed', 'source_planet_generator_generate_tiles_state_input.tiles_before', 'source_planet_generator_generate_tiles_state_input.seed_before', 'source_planet_generator_generate_tiles_state_input.sector_before', 'source_planet_generator_generate_tiles_state_input.width_before', 'source_planet_generator_generate_tiles_state_input.height_before', 'source_planet_generator_generate_tiles_state_input.rect_project_results', 'source_planet_generator_generate_tiles_state_input.gen_tile_results', 'source_planet_generator_generate_tiles_state_input.final_generate_throws', 'source_planet_generator_generate_tiles_state_result.tiles_after', 'source_planet_generator_generate_tiles_state_result.seed_after', 'source_planet_generator_generate_tiles_state_result.sector_after', 'source_planet_generator_generate_tiles_state_result.width_after', 'source_planet_generator_generate_tiles_state_result.height_after', 'source_planet_generator_generate_tiles_state_result.rand_seed', 'source_planet_generator_generate_tiles_state_result.ops', 'source_planet_generator_generate_tiles_state_result.cells', 'source_planet_generator_generate_tiles_state_result.final_shared_position', 'source_planet_generator_generate_tiles_state_result.final_generate_called', 'source_planet_generator_generate_tiles_state_result.thrown_error', 'source_planet_generator_generate_tiles_state_result.thrown_stage']


class C08PlanetGeneratorGenerateTilesTests(unittest.TestCase):
    def test_c08_planet_generator_generate_tiles_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PlanetGenerator.generate(Tiles,Sector,WorldParams)', ledger['N2922']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2922']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_planet_generator_generate_tiles_state', ledger['N2922']['godot_owner'])
        self.assertIn('/root/C08PlanetGeneratorGenerateTilesProof', ledger['N2922']['runtime_proof'])
        for name in ['test_c08_planet_generator_generate_tiles_registration', 'test_all_c08_planet_generator_generate_tiles_input_evidence_is_exact', 'test_planet_generator_generate_tiles_state', 'test_reference_graph_and_actual_c08_planet_generator_generate_tiles']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2922']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_generate_tiles_state'))
        self.assertTrue(ledger['N2922']['deferred_exprs'])
        self.assertTrue(any('substring' in d.lower() for d in ledger['N2922']['deferred_exprs']))

    def test_all_c08_planet_generator_generate_tiles_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_generate_tiles_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2922']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_generate_tiles_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_generator_generate_tiles_state(', state)
        self.assertLess(state.index('static func source_planet_generator_get_sector_size_state('), state.index('static func source_planet_generator_generate_tiles_state('))
        self.assertLess(state.index('static func source_planet_generator_generate_tiles_state('), state.index('static func source_asteroid_generator_asteroid_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_generate_tiles(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorGenerateTilesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_GENERATE_TILES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
