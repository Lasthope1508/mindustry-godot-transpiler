import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectiveValidateProof.gd'

PROOF_KEYS = ['ops_empty', 'ops_fresh_each_call', 'no_other_keys', 'result_dictionary', 'repeatable', 'ops_is_array', 'zero_param_call', 'base_hook_noop']

EXPECTED_EXPRS = ['        public void validate(){']

INPUT_SYMBOLS = ['source_map_objective_validate_state_result.ops']


class C08MapObjectiveValidateTests(unittest.TestCase):
    def test_c08_map_objective_validate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjective.validate()', ledger['N2794']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2794']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objective_validate_state', ledger['N2794']['godot_owner'])
        self.assertIn('/root/C08MapObjectiveValidateProof', ledger['N2794']['runtime_proof'])
        for name in ['test_c08_map_objective_validate_registration', 'test_all_c08_map_objective_validate_input_evidence_is_exact', 'test_map_objective_validate_state', 'test_reference_graph_and_actual_c08_map_objective_validate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2794']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objective_validate_state'))
        self.assertTrue(ledger['N2794']['deferred_exprs'])

    def test_all_c08_map_objective_validate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objective_validate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2794']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objective_validate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objective_validate_state(', state)
        self.assertLess(state.index('static func source_map_objectives_map_objective_type_name_state('), state.index('static func source_map_objective_validate_state('))
        self.assertLess(state.index('static func source_map_objective_validate_state('), state.index('static func source_map_objectives_research_objective_to_string_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objective_validate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectiveValidateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVE_VALIDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
