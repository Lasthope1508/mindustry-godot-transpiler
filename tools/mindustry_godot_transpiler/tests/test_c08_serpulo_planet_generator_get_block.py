import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorGetBlockProof.gd'

PROOF_KEYS = ['arr_index_temp_height', 'height_scale_clamp', 'tar_branch', 'visual_only_gate', 'metal_floor_near_base', 'dark_panel6_freq2', 'no_enemy_dst999', 'row_clamp_uses_columns']

EXPECTED_EXPRS = ['    Block getBlock(Vec3 position, boolean visualOnly){', '        float height = rawHeight(position);', '        float px = position.x * scl, py = position.y * scl, pz = position.z * scl;', '        float temp = Mathf.clamp(Math.abs(py * 2f) / (rad));', '        float tnoise = Simplex.noise3d(seed, 7, 0.56, 1f/3f, px, py + 999f - 0.1f, pz);', '        temp = Mathf.lerp(temp, tnoise, 0.5f);', '        height *= 1.2f;', '        float tar = Simplex.noise3d(seed, 4, 0.55f, 1f/2f, px, py + 999f, pz) * 0.3f + position.dst(0, 0, 1f) * 0.2f;', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', '        if(tar > 0.5f){', '            return tars.get(res, res);', '        if(visualOnly && position.within(basePos, 0.65f)){', '            float dst = 999f;', '                    dst = Math.min(dst, position.dst(sector.tile.v));', '                if(dst*0.85f + Simplex.noise3d(seed, 3, 0.4, 5.5f, position.x, position.y + 200f, position.z)*0.015f + ((basePos.dst(position) + 0.00f) % freq < freq/2f ? 1f : 0f) * 0.07f < 0.15f){', '                    return ((basePos.dst(position) + 0.01f) % freq2 < freq2*0.65f) ? Blocks.metalFloor : Blocks.darkPanel6;']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_get_block_state_input.seed', 'source_serpulo_planet_generator_get_block_state_input.scl', 'source_serpulo_planet_generator_get_block_state_input.position', 'source_serpulo_planet_generator_get_block_state_input.raw_height', 'source_serpulo_planet_generator_get_block_state_input.tnoise', 'source_serpulo_planet_generator_get_block_state_input.tar_noise', 'source_serpulo_planet_generator_get_block_state_input.arr', 'source_serpulo_planet_generator_get_block_state_input.visual_only', 'source_serpulo_planet_generator_get_block_state_input.metal_noise', 'source_serpulo_planet_generator_get_block_state_result.block', 'source_serpulo_planet_generator_get_block_state_result.temp', 'source_serpulo_planet_generator_get_block_state_result.height', 'source_serpulo_planet_generator_get_block_state_result.tar', 'source_serpulo_planet_generator_get_block_state_result.row', 'source_serpulo_planet_generator_get_block_state_result.col', 'source_serpulo_planet_generator_get_block_state_result.metal_checked', 'source_serpulo_planet_generator_get_block_state_result.ops']


class C08SerpuloPlanetGeneratorGetBlockTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_get_block_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.getBlock(Vec3, boolean)', ledger['N2805']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2805']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_block_state', ledger['N2805']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorGetBlockProof', ledger['N2805']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_get_block_registration', 'test_all_c08_serpulo_planet_generator_get_block_input_evidence_is_exact', 'test_serpulo_planet_generator_get_block_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_get_block']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2805']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_block_state'))
        self.assertTrue(ledger['N2805']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_get_block_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_block_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2805']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_get_block_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_planet_generator_get_block_state(', state)
        self.assertLess(state.index('static func source_serpulo_planet_generator_gen_tile_state('), state.index('static func source_serpulo_planet_generator_get_block_state('))
        self.assertLess(state.index('static func source_serpulo_planet_generator_get_block_state('), state.index('static func source_serpulo_planet_generator_noise_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_get_block(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorGetBlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_GET_BLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
