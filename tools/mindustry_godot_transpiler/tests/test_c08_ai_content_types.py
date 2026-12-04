import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
ROWS = [
    ('UnitCommand', 'SourceUnitCommandState.source_unit_command_get_content_type_state', 'source_unit_command_get_content_type_state_result', 'ContentType.unitCommand'),
    ('UnitStance', 'SourceUnitStanceState.source_unit_stance_get_content_type_state', 'source_unit_stance_get_content_type_state_result', 'ContentType.unitStance'),
]
PROOF_KEYS = ['command_exact_value', 'stance_exact_value', 'command_exact_keyset', 'stance_exact_keyset', 'both_values_are_strings', 'sibling_values_are_distinct', 'repeated_stateless_calls', 'transport_mutation_does_not_change_constant']


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08AiContentTypesTests(unittest.TestCase):
    def test_c08_ai_content_types_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3007' in ledger, 'AI content type cluster unregistered')
        entry = ledger['N3007']
        self.assertEqual(entry['java_source'].split('; '), ['core/src/mindustry/ai/UnitCommand.java', 'core/src/mindustry/ai/UnitStance.java'])
        self.assertEqual(entry['java_class'].split('; '), ['mindustry.ai.UnitCommand', 'mindustry.ai.UnitStance'])
        self.assertEqual(entry['java_method'].split('; '), ['UnitCommand.getContentType()', 'UnitStance.getContentType()'])
        self.assertEqual(entry['godot_owner'].split('; '), [row[1] for row in ROWS])
        self.assertEqual(entry['runtime_proof'], '/root/C08AiContentTypesProof')
        self.assertEqual(entry['source_symbols'], [row[2] + '.content_type' for row in ROWS])
        self.assertTrue(entry['deferred_exprs'])

    def test_all_c08_ai_content_types_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3007' in ledger, 'AI content type evidence absent')
        registry = read('source_symbol_registry.json', 'symbols')
        entry = ledger['N3007']
        sources = [(ROOT / 'mindustry-upstream' / name).read_text(encoding='utf-8') for name in entry['java_source'].split('; ')]
        for expression in entry['exact_exprs']:
            self.assertTrue(any(expression in source for source in sources), expression)
        for cls, owner, schema, constant in ROWS:
            symbol = registry[schema + '.content_type']
            self.assertEqual(symbol['godot_owner'], owner)
            self.assertEqual(symbol['java_source'], 'core/src/mindustry/ai/' + cls + '.java')
            self.assertEqual(symbol['java_method'], cls + '.getContentType()')
            self.assertEqual(symbol['java_expr'], 'return ' + constant + ';')
            self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))

    def test_ai_content_types_no_input_exact_string_contracts(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        for cls, owner, schema, constant in ROWS:
            self.assertTrue(owner in contracts, cls + ' content type contract absent')
            self.assertEqual(contracts[owner]['params'], [])
            self.assertEqual(contracts[owner]['return_type'], 'Dictionary')
            self.assertEqual(contracts[owner]['return_keys'], ['content_type'])
            self.assertEqual(set(schemas[schema]['keys']), {'content_type'})
            value = schemas[schema]['keys']['content_type']
            self.assertEqual(value['type'], 'String')
            self.assertEqual(value['java_expr'], 'return ' + constant + ';')
            self.assertIn('qualified', value['rule'])
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08AiContentTypesProof.gd').read_text(encoding='utf-8')
        for name in PROOF_KEYS:
            self.assertIn(name, proof)

    def test_reference_graph_and_actual_c08_ai_content_types(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AiContentTypesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_AI_CONTENT_TYPES_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for name in PROOF_KEYS:
            self.assertTrue(payloads[0][name], payloads[0])


if __name__ == '__main__':
    unittest.main()
