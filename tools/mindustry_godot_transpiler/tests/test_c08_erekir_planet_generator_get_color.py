import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirPlanetGeneratorGetColorProof.gd'

PROOF_KEYS = ['get_color_plain_block', 'get_color_alpha_from_albedo', 'get_color_crystalline_swaps', 'get_color_swap_uses_crystal_color', 'get_color_crystal_floor_no_swap', 'get_color_zero_albedo_alpha_one', 'get_color_full_albedo_alpha_zero', 'get_color_rgb_preserved']

EXPECTED_EXPRS = ['    public void getColor(Vec3 position, Color out){', '        Block block = getBlock(position);', '        if(block == Blocks.crystallineStone) block = Blocks.crystalFloor;', '        out.set(block.mapColor).a(1f - block.albedo);']

INPUT_SYMBOLS = ['source_erekir_planet_generator_get_color_input.block', 'source_erekir_planet_generator_get_color_input.map_color', 'source_erekir_planet_generator_get_color_input.albedo', 'source_erekir_planet_generator_get_color_input.crystal_map_color', 'source_erekir_planet_generator_get_color_input.crystal_albedo', 'source_erekir_planet_generator_get_color_result.block', 'source_erekir_planet_generator_get_color_result.color', 'source_erekir_planet_generator_get_color_result.swapped']


class C08ErekirPlanetGeneratorGetColorTests(unittest.TestCase):
    def test_c08_erekir_planet_generator_get_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirPlanetGenerator.getColor(Vec3, Color)', ledger['N2787']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2787']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_erekir_planet_generator_get_color_state', ledger['N2787']['godot_owner'])
        self.assertIn('/root/C08ErekirPlanetGeneratorGetColorProof', ledger['N2787']['runtime_proof'])
        for name in ['test_c08_erekir_planet_generator_get_color_registration', 'test_all_c08_erekir_planet_generator_get_color_input_evidence_is_exact', 'test_erekir_planet_generator_get_color_state', 'test_reference_graph_and_actual_c08_erekir_planet_generator_get_color']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2787']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_get_color_state'))
        self.assertTrue(ledger['N2787']['deferred_exprs'])

    def test_all_c08_erekir_planet_generator_get_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_get_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2787']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_planet_generator_get_color_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_erekir_planet_generator_get_height_state('), state_text.index('static func source_erekir_planet_generator_get_color_state('))
        self.assertLess(state_text.index('static func source_erekir_planet_generator_get_color_state('), state_text.index('static func source_erekir_planet_generator_get_size_scl_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_planet_generator_get_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirPlanetGeneratorGetColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_PLANET_GENERATOR_GET_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
