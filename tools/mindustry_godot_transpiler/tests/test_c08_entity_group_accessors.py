import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
METHODS = {
    'mapping_enabled': ('map', 'Variant', 'mapping_enabled', 'bool'),
    'is_empty': ('array', 'Array', 'is_empty', 'bool'),
    'size': ('array', 'Array', 'size', 'int'),
}
PROOF_KEYS = [
    'null_map_disabled', 'empty_map_enabled', 'populated_map_enabled',
    'opaque_nonnull_reference_enabled', 'map_identity_and_contents_preserved',
    'empty_logical_array_is_empty', 'empty_logical_array_size_zero',
    'singleton_is_not_empty', 'singleton_size_one', 'multiple_size_exact',
    'array_and_element_identities_preserved', 'queries_do_not_mutate_contents',
    'queries_observe_current_logical_entries', 'one_key_result_envelopes',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08EntityGroupAccessorsTests(unittest.TestCase):
    def test_c08_entity_group_accessors_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3004' in ledger, 'EntityGroup accessors not registered')
        entry = ledger['N3004']
        self.assertEqual(entry['java_source'], 'core/src/mindustry/entities/EntityGroup.java')
        self.assertEqual(entry['java_method'], 'EntityGroup.mappingEnabled()/EntityGroup.isEmpty()/EntityGroup.size()')
        self.assertEqual(entry['runtime_proof'], '/root/C08EntityGroupAccessorsProof')
        registry = read('source_symbol_registry.json', 'symbols')
        self.assertEqual(len(entry['source_symbols']), 6)
        for name in entry['source_symbols']:
            self.assertIn(name, registry)
        self.assertTrue(entry['deferred_exprs'])

    def test_all_c08_entity_group_accessors_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3004' in ledger, 'EntityGroup exact evidence absent')
        source = (ROOT / 'mindustry-upstream/core/src/mindustry/entities/EntityGroup.java').read_text(encoding='utf-8')
        for expr in ledger['N3004']['exact_exprs']:
            self.assertIn(expr, source)
        registry = read('source_symbol_registry.json', 'symbols')
        for name in ledger['N3004']['source_symbols']:
            self.assertIn(registry[name]['java_expr'], source)

    def test_entity_group_accessors_explicit_projection_contracts(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        for name, (param, typ, result, result_type) in METHODS.items():
            prefix = 'source_entity_group_' + name + '_state'
            owner = 'SourceEntityGroupState.' + prefix
            self.assertTrue(owner in contracts, 'EntityGroup query contract absent')
            self.assertEqual(contracts[owner]['params'], [{'name': param, 'type': typ, 'schema': prefix + '_input.' + param}])
            self.assertEqual(contracts[owner]['return_keys'], [result])
            self.assertEqual(set(schemas[prefix + '_input']['keys']), {param})
            self.assertEqual(schemas[prefix + '_input']['keys'][param]['type'], typ)
            self.assertEqual(set(schemas[prefix + '_result']['keys']), {result})
            self.assertEqual(schemas[prefix + '_result']['keys'][result]['type'], result_type)
        mapping = schemas['source_entity_group_mapping_enabled_state_input']['keys']['map']['rule']
        self.assertIn('null', mapping)
        self.assertIn('presence', mapping)
        array = schemas['source_entity_group_size_state_input']['keys']['array']['rule']
        self.assertIn('logical', array)
        self.assertIn('capacity', array)
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08EntityGroupAccessorsProof.gd').read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_entity_group_accessors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EntityGroupAccessorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ENTITY_GROUP_ACCESSORS_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for key in PROOF_KEYS:
            self.assertTrue(payloads[0][key], payloads[0])


if __name__ == '__main__':
    unittest.main()
