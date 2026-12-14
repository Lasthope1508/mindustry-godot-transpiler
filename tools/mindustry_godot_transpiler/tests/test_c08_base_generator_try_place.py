import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorTryPlaceProof.gd'

PROOF_KEYS = ['base_generator_try_place_delegate_op', 'base_generator_try_place_null_posc', 'base_generator_try_place_result_true', 'base_generator_try_place_result_false', 'base_generator_try_place_part_identity', 'base_generator_try_place_team_identity', 'base_generator_try_place_rand_identity', 'base_generator_try_place_coords_passthrough']

EXPECTED_EXPRS = ['    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand rand){', '        return tryPlace(part, x, y, team, rand, null);']

INPUT_SYMBOLS = ['source_base_generator_try_place_state_input.part', 'source_base_generator_try_place_state_input.x', 'source_base_generator_try_place_state_input.y', 'source_base_generator_try_place_state_input.team', 'source_base_generator_try_place_state_input.rand', 'source_base_generator_try_place_state_input.delegate_result', 'source_base_generator_try_place_state_result.ops', 'source_base_generator_try_place_state_result.result']


class C08BaseGeneratorTryPlaceTests(unittest.TestCase):
    def test_c08_base_generator_try_place_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.tryPlace(BasePart, int, int, Team, Rand)', ledger['N2767']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2767']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_try_place_state', ledger['N2767']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorTryPlaceProof', ledger['N2767']['runtime_proof'])
        for name in ['test_c08_base_generator_try_place_registration', 'test_all_c08_base_generator_try_place_input_evidence_is_exact', 'test_base_generator_try_place_state', 'test_reference_graph_and_actual_c08_base_generator_try_place']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2767']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_try_place_state'))
        self.assertTrue(ledger['N2767']['deferred_exprs'])

    def test_all_c08_base_generator_try_place_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_try_place_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2767']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_try_place_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_base_generator_try_place_state(', state)
        self.assertLess(state.index("static func source_base_generator_pass_state("), state.index("static func source_base_generator_try_place_state("))
        self.assertLess(state.index("static func source_base_generator_try_place_state("), state.index("static func source_base_generator_set_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_try_place(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorTryPlaceProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_TRY_PLACE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
