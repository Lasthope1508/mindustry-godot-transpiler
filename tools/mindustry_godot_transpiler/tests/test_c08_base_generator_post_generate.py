import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorPostGenerateProof.gd'

PROOF_KEYS = ['base_generator_post_generate_null_tiles_early', 'base_generator_post_generate_power_node_ops', 'base_generator_post_generate_battery_status', 'base_generator_post_generate_skips_non_center', 'base_generator_post_generate_skips_other_team', 'base_generator_post_generate_skips_other_block', 'base_generator_post_generate_visited_order', 'base_generator_post_generate_input_not_mutated']

EXPECTED_EXPRS = ['    public void postGenerate(){', '        if(tiles == null) return;', '        for(Tile tile : tiles){', '            if(tile.isCenter() && tile.team() == state.rules.waveTeam){', '                if(tile.block() instanceof PowerNode){', '                    tile.build.configureAny(new Point2[0]);', '                    tile.build.placed();', '                }else if(tile.block() instanceof Battery){', '                    tile.build.power.status = 1f;']

INPUT_SYMBOLS = ['source_base_generator_post_generate_state_input.tiles_present', 'source_base_generator_post_generate_state_input.tiles', 'source_base_generator_post_generate_state_input.wave_team', 'source_base_generator_post_generate_state_result.ops', 'source_base_generator_post_generate_state_result.tiles', 'source_base_generator_post_generate_state_result.returned_early']


class C08BaseGeneratorPostGenerateTests(unittest.TestCase):
    def test_c08_base_generator_post_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.postGenerate()', ledger['N2767']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2767']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_post_generate_state', ledger['N2767']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorPostGenerateProof', ledger['N2767']['runtime_proof'])
        for name in ['test_c08_base_generator_post_generate_registration', 'test_all_c08_base_generator_post_generate_input_evidence_is_exact', 'test_base_generator_post_generate_state', 'test_reference_graph_and_actual_c08_base_generator_post_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2767']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_post_generate_state'))
        self.assertTrue(ledger['N2767']['deferred_exprs'])

    def test_all_c08_base_generator_post_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_post_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2767']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_post_generate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_base_generator_post_generate_state(', state)
        self.assertLess(state.index("static func source_base_generator_get_difficulty_wall_state("), state.index("static func source_base_generator_post_generate_state("))
        self.assertLess(state.index("static func source_base_generator_post_generate_state("), state.index("static func source_base_generator_pass_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_post_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorPostGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_POST_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
