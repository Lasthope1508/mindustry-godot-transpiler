import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ObjectiveBuildProof.gd'

PROOF_KEYS = ['objective_build_no_ops', 'objective_build_table_identity', 'objective_build_null_table', 'objective_build_repeat_empty', 'objective_build_no_mutation', 'objective_build_dict_table', 'objective_build_keys', 'objective_build_default_only']

EXPECTED_EXPRS = ['        /** Build a display for this zone requirement.*/', '        default void build(Table table){', '        }']

INPUT_SYMBOLS = ['source_objective_build_state_input.table', 'source_objective_build_state_result.table', 'source_objective_build_state_result.ops']


class C08ObjectiveBuildTests(unittest.TestCase):
    def test_c08_objective_build_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Objectives.Objective.build(Table)', ledger['N2828']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2828']['source_symbols'])
        self.assertIn('SourceObjectivesState.source_objective_build_state', ledger['N2828']['godot_owner'])
        self.assertIn('/root/C08ObjectiveBuildProof', ledger['N2828']['runtime_proof'])
        for name in ['test_c08_objective_build_registration', 'test_all_c08_objective_build_input_evidence_is_exact', 'test_objective_build_state', 'test_reference_graph_and_actual_c08_objective_build']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2828']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceObjectivesState.source_objective_build_state'))
        self.assertTrue(ledger['N2828']['deferred_exprs'])

    def test_all_c08_objective_build_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceObjectivesState.source_objective_build_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Objectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2828']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_objective_build_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_objective_build_state(table: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_objectives_onplanet_to_string_state("),
            state.index("static func source_objective_build_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_objective_build(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ObjectiveBuildProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_OBJECTIVE_BUILD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
