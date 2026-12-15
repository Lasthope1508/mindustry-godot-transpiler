import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorPostGenerateProof.gd'

PROOF_KEYS = ['post_generate_no_enemy_base', 'post_generate_basegen_op', 'post_generate_waves_when_no_ground', 'post_generate_no_waves_with_ground', 'post_generate_waves_args', 'post_generate_tiles_identity', 'post_generate_op_order', 'post_generate_negative_ground_no_waves']

EXPECTED_EXPRS = ['    public void postGenerate(Tiles tiles){', '            basegen.postGenerate();', '            if(spawner.countGroundSpawns() == 0){', '                state.rules.spawns = Waves.generate(sector.threat, new Rand(sector.id), state.rules.attackMode, true, false);']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_post_generate_input.tiles', 'source_serpulo_planet_generator_post_generate_input.has_enemy_base', 'source_serpulo_planet_generator_post_generate_input.ground_spawns', 'source_serpulo_planet_generator_post_generate_input.threat', 'source_serpulo_planet_generator_post_generate_input.sector_id', 'source_serpulo_planet_generator_post_generate_input.attack_mode', 'source_serpulo_planet_generator_post_generate_result.tiles', 'source_serpulo_planet_generator_post_generate_result.ops', 'source_serpulo_planet_generator_post_generate_result.spawns_set']


class C08SerpuloPlanetGeneratorPostGenerateTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_post_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.postGenerate(Tiles)', ledger['N2787']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2787']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_post_generate_state', ledger['N2787']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorPostGenerateProof', ledger['N2787']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_post_generate_registration', 'test_all_c08_serpulo_planet_generator_post_generate_input_evidence_is_exact', 'test_serpulo_planet_generator_post_generate_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_post_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2787']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_post_generate_state'))
        self.assertTrue(ledger['N2787']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_post_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_post_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2787']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_post_generate_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_blank_planet_generator_generate_state('), state_text.index('static func source_serpulo_planet_generator_post_generate_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_post_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorPostGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_POST_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
