import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
OWNER = 'SourceEntityGroupState.source_entity_group_use_tree_state'
PREFIX = 'source_entity_group_use_tree_state'
PROOF_KEYS = [
    'null_tree_disabled', 'empty_allocated_tree_enabled',
    'populated_token_enabled', 'token_contents_and_identity_preserved',
    'refcounted_token_enabled', 'refcounted_identity_and_contents_preserved',
    'repeated_null_and_nonnull_queries', 'one_key_bool_envelopes',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08EntityGroupUseTreeTests(unittest.TestCase):
    def test_c08_entity_group_use_tree_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3005' in ledger, 'EntityGroup.useTree unregistered')
        entry = ledger['N3005']
        self.assertEqual(entry['java_source'], 'core/src/mindustry/entities/EntityGroup.java')
        self.assertEqual(entry['java_method'], 'EntityGroup.useTree()')
        self.assertEqual(entry['godot_owner'], OWNER)
        self.assertEqual(entry['runtime_proof'], '/root/C08EntityGroupUseTreeProof')
        registry = read('source_symbol_registry.json', 'symbols')
        self.assertEqual(len(entry['source_symbols']), 2)
        self.assertTrue(all(registry[n]['godot_owner'] == OWNER for n in entry['source_symbols']))
        self.assertTrue(entry['deferred_exprs'])

    def test_all_c08_entity_group_use_tree_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3005' in ledger, 'EntityGroup.useTree evidence absent')
        entry = ledger['N3005']
        source = (ROOT / 'mindustry-upstream' / entry['java_source']).read_text(encoding='utf-8')
        for expr in entry['exact_exprs']:
            self.assertIn(expr, source)
        registry = read('source_symbol_registry.json', 'symbols')
        for name in entry['source_symbols']:
            self.assertIn(registry[name]['java_expr'], source)

    def test_entity_group_use_tree_opaque_nullable_contract(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        self.assertTrue(OWNER in contracts, 'EntityGroup.useTree contract absent')
        self.assertEqual(contracts[OWNER]['params'], [{'name': 'tree', 'type': 'Variant', 'schema': PREFIX + '_input.tree'}])
        self.assertEqual(contracts[OWNER]['return_keys'], ['use_tree'])
        inputs = schemas[PREFIX + '_input']['keys']
        outputs = schemas[PREFIX + '_result']['keys']
        self.assertEqual(set(inputs), {'tree'})
        self.assertEqual(inputs['tree']['type'], 'Variant')
        self.assertIn('presence', inputs['tree']['rule'])
        self.assertIn('nullable', inputs['tree']['rule'])
        self.assertEqual(set(outputs), {'use_tree'})
        self.assertEqual(outputs['use_tree']['type'], 'bool')
        self.assertEqual(outputs['use_tree']['java_expr'], 'return tree != null;')
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08EntityGroupUseTreeProof.gd').read_text(encoding='utf-8')
        for name in PROOF_KEYS:
            self.assertIn(name, proof)

    def test_reference_graph_and_actual_c08_entity_group_use_tree(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EntityGroupUseTreeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ENTITY_GROUP_USE_TREE_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for name in PROOF_KEYS:
            self.assertTrue(payloads[0][name], payloads[0])


if __name__ == '__main__':
    unittest.main()
