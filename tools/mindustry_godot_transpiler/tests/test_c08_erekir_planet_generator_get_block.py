import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirPlanetGeneratorGetBlockProof.gd'

PROOF_KEYS = ['terrain_index_height', 'crystalline_return', 'crystalline_threshold_strict', 'carbon_return', 'carbon_threshold_strict', 'ark_beryllic', 'ark_short_circuit_and_regolith', 'red_stone_override']

EXPECTED_EXPRS = ['    Block getBlock(Vec3 position){', '        float px = position.x, py = position.y, pz = position.z;', '        float ice = rawTemp(position);', '        float height = rawHeight(position);', '        height *= 1.2f;', '        height = Mathf.clamp(height);', '        Block result = terrain[Mathf.clamp((int)(height * terrain.length), 0, terrain.length - 1)];', '        if(ice < 0.3 + Math.abs(Ridged.noise3d(seed + crystalSeed, px + 4f, py + 8f, pz + 1f, crystalOct, crystalScl)) * crystalMag){', '            return Blocks.crystallineStone;', '        if(ice < 0.6){', '            if(result == Blocks.rhyolite || result == Blocks.yellowStone || result == Blocks.regolith){', '        if(ice < redThresh - noArkThresh && Ridged.noise3d(seed + arkSeed, px + 2f, py + 8f, pz + 1f, arkOct, arkScl) > arkThresh){', '            result = Blocks.beryllicStone;', '        if(ice > redThresh){', '            result = Blocks.redStone;', '        }else if(ice > redThresh - 0.4f){', '            result = Blocks.regolith;', '        return result;']

INPUT_SYMBOLS = ['source_erekir_planet_generator_get_block_state_input.seed', 'source_erekir_planet_generator_get_block_state_input.position', 'source_erekir_planet_generator_get_block_state_input.ice', 'source_erekir_planet_generator_get_block_state_input.raw_height', 'source_erekir_planet_generator_get_block_state_input.ridged_crystal', 'source_erekir_planet_generator_get_block_state_input.ridged_ark', 'source_erekir_planet_generator_get_block_state_input.terrain', 'source_erekir_planet_generator_get_block_state_input.crystal_seed', 'source_erekir_planet_generator_get_block_state_input.crystal_oct', 'source_erekir_planet_generator_get_block_state_input.crystal_scl', 'source_erekir_planet_generator_get_block_state_input.crystal_mag', 'source_erekir_planet_generator_get_block_state_input.ark_seed', 'source_erekir_planet_generator_get_block_state_input.ark_oct', 'source_erekir_planet_generator_get_block_state_input.ark_scl', 'source_erekir_planet_generator_get_block_state_input.ark_thresh', 'source_erekir_planet_generator_get_block_state_input.red_thresh', 'source_erekir_planet_generator_get_block_state_input.no_ark_thresh', 'source_erekir_planet_generator_get_block_state_result.block', 'source_erekir_planet_generator_get_block_state_result.height', 'source_erekir_planet_generator_get_block_state_result.index', 'source_erekir_planet_generator_get_block_state_result.ark_checked', 'source_erekir_planet_generator_get_block_state_result.ops']


class C08ErekirPlanetGeneratorGetBlockTests(unittest.TestCase):
    def test_c08_erekir_planet_generator_get_block_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirPlanetGenerator.getBlock(Vec3)', ledger['N2806']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2806']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_erekir_planet_generator_get_block_state', ledger['N2806']['godot_owner'])
        self.assertIn('/root/C08ErekirPlanetGeneratorGetBlockProof', ledger['N2806']['runtime_proof'])
        for name in ['test_c08_erekir_planet_generator_get_block_registration', 'test_all_c08_erekir_planet_generator_get_block_input_evidence_is_exact', 'test_erekir_planet_generator_get_block_state', 'test_reference_graph_and_actual_c08_erekir_planet_generator_get_block']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2806']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_get_block_state'))
        self.assertTrue(ledger['N2806']['deferred_exprs'])

    def test_all_c08_erekir_planet_generator_get_block_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_get_block_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2806']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_planet_generator_get_block_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_erekir_planet_generator_get_block_state(', state)
        self.assertLess(state.index('static func source_erekir_planet_generator_raw_temp_state('), state.index('static func source_erekir_planet_generator_get_block_state('))
        self.assertLess(state.index('static func source_erekir_planet_generator_get_block_state('), state.index('static func source_erekir_planet_generator_gen_tile_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_planet_generator_get_block(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirPlanetGeneratorGetBlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_PLANET_GENERATOR_GET_BLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
