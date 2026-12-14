import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorGetDifficultyWallProof.gd'

PROOF_KEYS = ['base_generator_get_difficulty_wall_select_predicate', 'base_generator_get_difficulty_wall_sort_build_time', 'base_generator_get_difficulty_wall_frac_index', 'base_generator_get_difficulty_wall_clamp_high', 'base_generator_get_difficulty_wall_clamp_low', 'base_generator_get_difficulty_wall_empty_null', 'base_generator_get_difficulty_wall_nan_zero', 'base_generator_get_difficulty_wall_input_not_mutated']

EXPECTED_EXPRS = ['    public static Block getDifficultyWall(int size, float difficulty){', '        Seq<Block> wallsSmall = content.blocks().select(b -> b instanceof Wall && b.isVanilla() && b.size == size', '            && !b.insulated && b.buildVisibility == BuildVisibility.shown', '            && !(b instanceof Door)', '            && b.isOnPlanet(state.getPlanet()));', '        wallsSmall.sort(b -> b.buildTime);', '        return wallsSmall.getFrac(difficulty * 0.91f);']

INPUT_SYMBOLS = ['source_base_generator_get_difficulty_wall_state_input.size', 'source_base_generator_get_difficulty_wall_state_input.difficulty', 'source_base_generator_get_difficulty_wall_state_input.blocks', 'source_base_generator_get_difficulty_wall_state_result.wall', 'source_base_generator_get_difficulty_wall_state_result.selected', 'source_base_generator_get_difficulty_wall_state_result.index', 'source_base_generator_get_difficulty_wall_state_result.frac']


class C08BaseGeneratorGetDifficultyWallTests(unittest.TestCase):
    def test_c08_base_generator_get_difficulty_wall_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.getDifficultyWall(int, float)', ledger['N2767']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2767']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_get_difficulty_wall_state', ledger['N2767']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorGetDifficultyWallProof', ledger['N2767']['runtime_proof'])
        for name in ['test_c08_base_generator_get_difficulty_wall_registration', 'test_all_c08_base_generator_get_difficulty_wall_input_evidence_is_exact', 'test_base_generator_get_difficulty_wall_state', 'test_reference_graph_and_actual_c08_base_generator_get_difficulty_wall']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2767']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_get_difficulty_wall_state'))
        self.assertTrue(ledger['N2767']['deferred_exprs'])

    def test_all_c08_base_generator_get_difficulty_wall_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_get_difficulty_wall_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2767']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_get_difficulty_wall_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_base_generator_get_difficulty_wall_state(', state)
        self.assertLess(state.index("static func source_base_generator_get_difficulty_wall_state("), state.index("static func source_base_generator_post_generate_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_get_difficulty_wall(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorGetDifficultyWallProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_GET_DIFFICULTY_WALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
