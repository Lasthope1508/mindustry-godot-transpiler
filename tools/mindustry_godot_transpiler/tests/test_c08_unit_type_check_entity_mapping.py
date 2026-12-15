import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeCheckEntityMappingProof.gd'

PROOF_KEYS = ['unit_type_check_entity_mapping_constructor_null_throws', 'unit_type_check_entity_mapping_name_map_put', 'unit_type_check_entity_mapping_name_already_mapped', 'unit_type_check_entity_mapping_class_unmapped_throws', 'unit_type_check_entity_mapping_class_id_mismatch_throws', 'unit_type_check_entity_mapping_mapped_id_short_circuit', 'unit_type_check_entity_mapping_put_before_throw', 'unit_type_check_entity_mapping_result_shape']

EXPECTED_EXPRS = ['    protected void checkEntityMapping(Unit example){', '        if(EntityMapping.map(name) == null) EntityMapping.nameMap.put(name, constructor);', '        int classId = example.classId();', '        EntityMapping.map(classId) == null ||', '            String type = example.getClass().getSimpleName();']

INPUT_SYMBOLS = ['source_unit_type_check_entity_mapping_state_input.name', 'source_unit_type_check_entity_mapping_state_input.constructor_present', 'source_unit_type_check_entity_mapping_state_input.name_mapped', 'source_unit_type_check_entity_mapping_state_input.class_id', 'source_unit_type_check_entity_mapping_state_input.class_mapped', 'source_unit_type_check_entity_mapping_state_input.mapped_class_id', 'source_unit_type_check_entity_mapping_state_input.example_class_name', 'source_unit_type_check_entity_mapping_state_result.ops', 'source_unit_type_check_entity_mapping_state_result.name_map_put', 'source_unit_type_check_entity_mapping_state_result.mapped_id_checked', 'source_unit_type_check_entity_mapping_state_result.throws']


class C08UnitTypeCheckEntityMappingTests(unittest.TestCase):
    def test_c08_unit_type_check_entity_mapping_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.checkEntityMapping(Unit)', ledger['N2802']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2802']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_check_entity_mapping_state', ledger['N2802']['godot_owner'])
        self.assertIn('/root/C08UnitTypeCheckEntityMappingProof', ledger['N2802']['runtime_proof'])
        for name in ['test_c08_unit_type_check_entity_mapping_registration', 'test_all_c08_unit_type_check_entity_mapping_input_evidence_is_exact', 'test_unit_type_check_entity_mapping_state', 'test_reference_graph_and_actual_c08_unit_type_check_entity_mapping']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2802']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_check_entity_mapping_state'))
        self.assertTrue(ledger['N2802']['deferred_exprs'])

    def test_all_c08_unit_type_check_entity_mapping_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_check_entity_mapping_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2802']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_check_entity_mapping_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_check_entity_mapping_state(name: String, constructor_present: bool, name_mapped: bool, class_id: int, class_mapped: bool, mapped_class_id: int, example_class_name: String) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_unit_type_get_first_requirements_state('),
            state.index('static func source_unit_type_check_entity_mapping_state('),
        )
        self.assertLess(
            state.index('static func source_unit_type_check_entity_mapping_state('),
            state.index('static func source_unit_type_research_requirements_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_check_entity_mapping(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeCheckEntityMappingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_CHECK_ENTITY_MAPPING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
