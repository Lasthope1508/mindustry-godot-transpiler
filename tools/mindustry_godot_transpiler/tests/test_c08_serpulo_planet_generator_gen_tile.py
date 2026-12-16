import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorGenTileProof.gd'

PROOF_KEYS = ['dark_panel6_swapped', 'panel3_wall_used', 'other_floor_kept', 'ridged_strict', 'air_overrides_wall', 'get_block_visual_only_false', 'ridged_ops_params', 'floor_kept_when_air']

EXPECTED_EXPRS = ['    public void genTile(Vec3 position, TileGen tile){', '        tile.floor = getBlock(position, false);', '        if(tile.floor == Blocks.darkPanel6) tile.floor = Blocks.darkPanel3;', '        tile.block = tile.floor.asFloor().wall;', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, 22) > 0.31){', '            tile.block = Blocks.air;']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_gen_tile_state_input.seed', 'source_serpulo_planet_generator_gen_tile_state_input.position', 'source_serpulo_planet_generator_gen_tile_state_input.block', 'source_serpulo_planet_generator_gen_tile_state_input.floor_wall', 'source_serpulo_planet_generator_gen_tile_state_input.ridged', 'source_serpulo_planet_generator_gen_tile_state_result.floor', 'source_serpulo_planet_generator_gen_tile_state_result.block', 'source_serpulo_planet_generator_gen_tile_state_result.swapped', 'source_serpulo_planet_generator_gen_tile_state_result.ops']


class C08SerpuloPlanetGeneratorGenTileTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_gen_tile_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.genTile(Vec3, TileGen)', ledger['N2805']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2805']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_gen_tile_state', ledger['N2805']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorGenTileProof', ledger['N2805']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_gen_tile_registration', 'test_all_c08_serpulo_planet_generator_gen_tile_input_evidence_is_exact', 'test_serpulo_planet_generator_gen_tile_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_gen_tile']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2805']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_gen_tile_state'))
        self.assertTrue(ledger['N2805']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_gen_tile_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_gen_tile_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2805']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_gen_tile_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_planet_generator_gen_tile_state(', state)
        self.assertLess(state.index('static func source_serpulo_planet_generator_get_height_state('), state.index('static func source_serpulo_planet_generator_gen_tile_state('))
        self.assertLess(state.index('static func source_serpulo_planet_generator_gen_tile_state('), state.index('static func source_serpulo_planet_generator_get_block_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_gen_tile(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorGenTileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_GEN_TILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
