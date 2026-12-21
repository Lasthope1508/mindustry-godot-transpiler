import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorGetColorProof.gd'

PROOF_KEYS = ['salt_swap', 'non_salt_passthrough', 'alpha_from_albedo', 'rgb_from_map_color', 'sand_color_used', 'sand_albedo_used', 'visual_only_true', 'position_echo']

EXPECTED_EXPRS = ['        Block block = getBlock(position, true);', '        if(block == Blocks.salt) block = Blocks.sand;']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_get_color_state_input.position', 'source_serpulo_planet_generator_get_color_state_input.block', 'source_serpulo_planet_generator_get_color_state_input.map_color', 'source_serpulo_planet_generator_get_color_state_input.albedo', 'source_serpulo_planet_generator_get_color_state_input.sand_map_color', 'source_serpulo_planet_generator_get_color_state_input.sand_albedo', 'source_serpulo_planet_generator_get_color_state_result.block', 'source_serpulo_planet_generator_get_color_state_result.color', 'source_serpulo_planet_generator_get_color_state_result.swapped', 'source_serpulo_planet_generator_get_color_state_result.ops']


class C08SerpuloPlanetGeneratorGetColorTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_get_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.getColor(Vec3,Color)', ledger['N2872']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2872']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_color_state', ledger['N2872']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorGetColorProof', ledger['N2872']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_get_color_registration', 'test_all_c08_serpulo_planet_generator_get_color_input_evidence_is_exact', 'test_serpulo_planet_generator_get_color_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_get_color']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2872']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_color_state'))
        self.assertTrue(ledger['N2872']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2787' in d for d in ledger['N2872']['deferred_exprs']))

    def test_all_c08_serpulo_planet_generator_get_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2872']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_get_color_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_planet_generator_get_color_state(', state)
        self.assertLess(state.index('static func source_serpulo_planet_generator_get_height_state('), state.index('static func source_serpulo_planet_generator_get_color_state('))
        self.assertLess(state.index('static func source_serpulo_planet_generator_get_color_state('), state.index('static func source_serpulo_get_emissive_color_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_get_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorGetColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_GET_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
