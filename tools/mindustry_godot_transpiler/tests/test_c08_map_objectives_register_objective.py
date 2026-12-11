import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesRegisterObjectiveProof.gd'

PROOF_KEYS = ['register_objective_appends_in_order', 'register_objective_derived_names', 'register_objective_class_tags', 'register_objective_camelize_first_lower', 'register_objective_empty_noop', 'register_objective_replace_all', 'register_objective_input_untouched', 'register_objective_deterministic']

EXPECTED_EXPRS = ['    public static void registerObjective(Prov<? extends MapObjective>... providers){', '            allObjectiveTypes.add(prov);', '            Class<? extends MapObjective> type = prov.get().getClass();', '            String name = type.getSimpleName().replace("Objective", "");', '            JsonIO.classTag(Strings.camelize(name), type);', '            JsonIO.classTag(name, type);']

INPUT_SYMBOLS = ['source_map_objectives_register_objective_input.providers', 'source_map_objectives_register_objective_input.all_objective_types', 'source_map_objectives_register_objective_result.all_objective_types', 'source_map_objectives_register_objective_result.class_tags', 'source_map_objectives_register_objective_result.derived_names']


class C08MapObjectivesRegisterObjectiveTests(unittest.TestCase):
    def test_c08_map_objectives_register_objective_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.registerObjective(Prov<? extends MapObjective>...)', ledger['N2706']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2706']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_register_objective_state', ledger['N2706']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesRegisterObjectiveProof', ledger['N2706']['runtime_proof'])
        for name in ['test_c08_map_objectives_register_objective_registration', 'test_all_c08_map_objectives_register_objective_input_evidence_is_exact', 'test_map_objectives_register_objective_state', 'test_reference_graph_and_actual_c08_map_objectives_register_objective']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2706']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_register_objective_state'))
        self.assertTrue(ledger['N2706']['deferred_exprs'])

    def test_all_c08_map_objectives_register_objective_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_register_objective_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2706']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_register_objective_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_markers_size_state('), state_text.index('static func source_map_objectives_register_objective_state('))
        self.assertLess(state_text.index('static func source_map_objectives_register_objective_state('), state_text.index('static func source_map_objectives_register_marker_state('))
        self.assertIn('static func source_map_objectives_register_objective_state(providers: Array, all_objective_types: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_register_objective(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesRegisterObjectiveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_REGISTER_OBJECTIVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
