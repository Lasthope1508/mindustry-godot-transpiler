import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ResearchObjectiveValidateProof.gd'

PROOF_KEYS = ['research_objective_validate_null_content_defaults_to_copper', 'research_objective_validate_non_null_content_kept', 'research_objective_validate_empty_string_content_kept', 'research_objective_validate_zero_content_kept', 'research_objective_validate_false_content_kept', 'research_objective_validate_copper_value_from_frame', 'research_objective_validate_validate_idempotent', 'research_objective_validate_single_key_envelope']

EXPECTED_EXPRS = ['        public void validate(){', '            if(content == null) content = Items.copper;', '    public static class ResearchObjective extends MapObjective{']

INPUT_SYMBOLS = ['source_research_objective_validate_input.content', 'source_research_objective_validate_input.copper', 'source_research_objective_validate_result.content']


class C08ResearchObjectiveValidateTests(unittest.TestCase):
    def test_c08_research_objective_validate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.ResearchObjective.validate()', ledger['N2681']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2681']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_research_objective_validate_state', ledger['N2681']['godot_owner'])
        self.assertIn('/root/C08ResearchObjectiveValidateProof', ledger['N2681']['runtime_proof'])
        for name in ['test_c08_research_objective_validate_registration', 'test_all_c08_research_objective_validate_input_evidence_is_exact', 'test_research_objective_validate_state', 'test_reference_graph_and_actual_c08_research_objective_validate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2681']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_research_objective_validate_state'))
        self.assertTrue(ledger['N2681']['deferred_exprs'])

    def test_all_c08_research_objective_validate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_research_objective_validate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2681']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_research_objective_validate_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_destroy_core_objective_text_state('), state_text.index('static func source_map_objectives_research_objective_validate_state('))
        self.assertLess(state_text.index('static func source_map_objectives_research_objective_validate_state('), state_text.index('static func source_map_objectives_produce_objective_validate_state('))
        self.assertIn('static func source_map_objectives_research_objective_validate_state(content: Variant, copper: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_research_objective_validate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ResearchObjectiveValidateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RESEARCH_OBJECTIVE_VALIDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
