import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeGetDependenciesProof.gd'

PROOF_KEYS = ['reconstructor_match', 'non_reconstructor_skipped', 'recipe_result_only', 'duplicate_recipes_kept', 'research_items_after_blocks', 'no_match_empty', 'short_recipe_error_prefix', 'null_stack_error_prefix']

EXPECTED_EXPRS = ['        //units require reconstructors being researched', '            if(block instanceof Reconstructor r){', '                for(UnitType[] recipe : r.upgrades){', '                    //result of reconstruction is this, so it must be a dependency', '                    if(recipe[1] == this){', '                        cons.get(block);', '        for(ItemStack stack : researchRequirements()){']

INPUT_SYMBOLS = ['source_unit_type_get_dependencies_state_input.blocks', 'source_unit_type_get_dependencies_state_input.research_requirements', 'source_unit_type_get_dependencies_state_input.self_unit', 'source_unit_type_get_dependencies_state_result.dependencies', 'source_unit_type_get_dependencies_state_result.ops', 'source_unit_type_get_dependencies_state_result.error']


class C08UnitTypeGetDependenciesTests(unittest.TestCase):
    def test_c08_unit_type_get_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.getDependencies(Cons<UnlockableContent>)', ledger['N2871']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2871']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_get_dependencies_state', ledger['N2871']['godot_owner'])
        self.assertIn('/root/C08UnitTypeGetDependenciesProof', ledger['N2871']['runtime_proof'])
        for name in ['test_c08_unit_type_get_dependencies_registration', 'test_all_c08_unit_type_get_dependencies_input_evidence_is_exact', 'test_unit_type_get_dependencies_state', 'test_reference_graph_and_actual_c08_unit_type_get_dependencies']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2871']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_dependencies_state'))
        self.assertTrue(ledger['N2871']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N1316' in d for d in ledger['N2871']['deferred_exprs']))

    def test_all_c08_unit_type_get_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_dependencies_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2871']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_get_dependencies_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_get_dependencies_state(', state)
        self.assertLess(state.index('static func source_unit_type_get_first_requirements_state('), state.index('static func source_unit_type_get_dependencies_state('))
        self.assertLess(state.index('static func source_unit_type_get_dependencies_state('), state.index('static func source_unit_type_check_entity_mapping_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_get_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeGetDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_GET_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
