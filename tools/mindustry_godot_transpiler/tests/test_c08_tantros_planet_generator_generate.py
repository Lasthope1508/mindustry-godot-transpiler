import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TantrosPlanetGeneratorGenerateProof.gd'

PROOF_KEYS = ['wall_when_neighbor_dark', 'center_darkness_ignored', 'max_zero_no_wall', 'nan_darkness_no_wall', 'loadout_center_int_division', 'noise_evaluated_every_tile', 'block_sets_count_changed_only', 'floor_overlay_passthrough']

EXPECTED_EXPRS = ['    protected void generate(){', '        pass((x, y) -> {', '            float max = 0;', '            for(Point2 p : Geometry.d8){', '                max = Math.max(max, world.getDarkness(x + p.x, y + p.y));', '            if(max > 0){', '                block = floor.asFloor().wall;', '            if(noise(x, y, 40f, 1f) > 0.9){', '        Schematics.placeLaunchLoadout(width / 2, height / 2);']

INPUT_SYMBOLS = ['source_tantros_planet_generator_generate_state_input.width', 'source_tantros_planet_generator_generate_state_input.height', 'source_tantros_planet_generator_generate_state_input.floor', 'source_tantros_planet_generator_generate_state_input.block', 'source_tantros_planet_generator_generate_state_input.overlay', 'source_tantros_planet_generator_generate_state_input.floor_wall', 'source_tantros_planet_generator_generate_state_input.darkness', 'source_tantros_planet_generator_generate_state_input.noise', 'source_tantros_planet_generator_generate_state_result.floor', 'source_tantros_planet_generator_generate_state_result.block', 'source_tantros_planet_generator_generate_state_result.overlay', 'source_tantros_planet_generator_generate_state_result.block_sets', 'source_tantros_planet_generator_generate_state_result.noise_evaluated', 'source_tantros_planet_generator_generate_state_result.ops']


class C08TantrosPlanetGeneratorGenerateTests(unittest.TestCase):
    def test_c08_tantros_planet_generator_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TantrosPlanetGenerator.generate()', ledger['N2806']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2806']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_tantros_planet_generator_generate_state', ledger['N2806']['godot_owner'])
        self.assertIn('/root/C08TantrosPlanetGeneratorGenerateProof', ledger['N2806']['runtime_proof'])
        for name in ['test_c08_tantros_planet_generator_generate_registration', 'test_all_c08_tantros_planet_generator_generate_input_evidence_is_exact', 'test_tantros_planet_generator_generate_state', 'test_reference_graph_and_actual_c08_tantros_planet_generator_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2806']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_tantros_planet_generator_generate_state'))
        self.assertTrue(ledger['N2806']['deferred_exprs'])

    def test_all_c08_tantros_planet_generator_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_tantros_planet_generator_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2806']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tantros_planet_generator_generate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_tantros_planet_generator_generate_state(', state)
        self.assertLess(state.index('static func source_tantros_planet_generator_gen_tile_state('), state.index('static func source_tantros_planet_generator_generate_state('))
        self.assertLess(state.index('static func source_tantros_planet_generator_generate_state('), state.index('static func source_tantros_planet_generator_raw_height_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tantros_planet_generator_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TantrosPlanetGeneratorGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TANTROS_PLANET_GENERATOR_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
