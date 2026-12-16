import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirPlanetGeneratorGenTileProof.gd'

PROOF_KEYS = ['rhyolite_chance_crater', 'rhyolite_no_chance', 'non_rhyolite_chance_unchecked', 'air_strict_threshold', 'carbon_overrides_floor_not_block', 'carbon_strict', 'ops_params', 'wall_from_final_floor']

EXPECTED_EXPRS = ['    public void genTile(Vec3 position, TileGen tile){', '        tile.floor = getBlock(position);', '        if(tile.floor == Blocks.rhyolite && rand.chance(0.01)){', '            tile.floor = Blocks.rhyoliteCrater;', '        tile.block = tile.floor.asFloor().wall;', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, airScl) > airThresh){', '        if(Ridged.noise3d(seed + 2, position.x, position.y + 4f, position.z, 3, 6f) > 0.6){', '            tile.floor = Blocks.carbonStone;']

INPUT_SYMBOLS = ['source_erekir_planet_generator_gen_tile_state_input.seed', 'source_erekir_planet_generator_gen_tile_state_input.position', 'source_erekir_planet_generator_gen_tile_state_input.block', 'source_erekir_planet_generator_gen_tile_state_input.chance_result', 'source_erekir_planet_generator_gen_tile_state_input.ridged_air', 'source_erekir_planet_generator_gen_tile_state_input.ridged_carbon', 'source_erekir_planet_generator_gen_tile_state_result.floor', 'source_erekir_planet_generator_gen_tile_state_result.block', 'source_erekir_planet_generator_gen_tile_state_result.chance_checked', 'source_erekir_planet_generator_gen_tile_state_result.ops']


class C08ErekirPlanetGeneratorGenTileTests(unittest.TestCase):
    def test_c08_erekir_planet_generator_gen_tile_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirPlanetGenerator.genTile(Vec3, TileGen)', ledger['N2805']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2805']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_erekir_planet_generator_gen_tile_state', ledger['N2805']['godot_owner'])
        self.assertIn('/root/C08ErekirPlanetGeneratorGenTileProof', ledger['N2805']['runtime_proof'])
        for name in ['test_c08_erekir_planet_generator_gen_tile_registration', 'test_all_c08_erekir_planet_generator_gen_tile_input_evidence_is_exact', 'test_erekir_planet_generator_gen_tile_state', 'test_reference_graph_and_actual_c08_erekir_planet_generator_gen_tile']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2805']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_gen_tile_state'))
        self.assertTrue(ledger['N2805']['deferred_exprs'])

    def test_all_c08_erekir_planet_generator_gen_tile_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_gen_tile_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2805']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_planet_generator_gen_tile_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_erekir_planet_generator_gen_tile_state(', state)
        self.assertLess(state.index('static func source_erekir_planet_generator_raw_temp_state('), state.index('static func source_erekir_planet_generator_gen_tile_state('))
        self.assertLess(state.index('static func source_erekir_planet_generator_gen_tile_state('), state.index('static func source_serpulo_planet_generator_raw_height_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_planet_generator_gen_tile(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirPlanetGeneratorGenTileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_PLANET_GENERATOR_GEN_TILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
