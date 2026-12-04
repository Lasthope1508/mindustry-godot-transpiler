import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
NEXT = 'SourceEntityGroupState.source_entity_group_next_id_state'
CHECK = 'SourceEntityGroupState.source_entity_group_check_next_id_state'
PROOF_KEYS = [
    'next_zero_returns_before_increment', 'next_threshold_minus_two', 'next_threshold_minus_one',
    'next_threshold_resets', 'next_threshold_plus_one_resets',
    'next_max_resets', 'next_min_and_negative_values',
    'check_preserves_larger_counter', 'check_equal_advances',
    'check_negative_cases', 'check_negative_id_does_not_lower_zero', 'check_max_minus_one_sets_max',
    'check_max_wraps_before_integer_max', 'check_min_counter_and_max_argument',
    'check_min_argument', 'integer_result_and_counter_types',
    'shared_alias_interleaving', 'high_check_then_next_resets',
    'preserves_frame_and_extension_identity', 'check_void_mutation_observed',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08EntityGroupIdCounterTests(unittest.TestCase):
    def test_c08_entity_group_id_counter_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3006' in ledger, 'EntityGroup ID methods unregistered')
        entry = ledger['N3006']
        self.assertEqual(entry['java_source'], 'core/src/mindustry/entities/EntityGroup.java')
        self.assertEqual(entry['java_method'], 'EntityGroup.nextId()/EntityGroup.checkNextId(int id)')
        self.assertEqual(entry['runtime_proof'], '/root/C08EntityGroupIdCounterProof')
        registry = read('source_symbol_registry.json', 'symbols')
        self.assertTrue(all(name in registry for name in entry['source_symbols']))
        self.assertEqual({registry[name]['godot_owner'] for name in entry['source_symbols']}, {NEXT, CHECK})
        self.assertTrue(entry['deferred_exprs'])

    def test_all_c08_entity_group_id_counter_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3006' in ledger, 'EntityGroup ID evidence absent')
        entry = ledger['N3006']
        source = (ROOT / 'mindustry-upstream' / entry['java_source']).read_text(encoding='utf-8')
        for expression in entry['exact_exprs']:
            self.assertIn(expression, source)
        registry = read('source_symbol_registry.json', 'symbols')
        for name in entry['source_symbols']:
            self.assertIn(registry[name]['java_expr'], source)

    def test_entity_group_id_counter_shared_static_int32_contract(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        self.assertTrue(NEXT in contracts and CHECK in contracts, 'EntityGroup shared static contract absent')
        self.assertEqual([p['name'] for p in contracts[NEXT]['params']], ['frame'])
        self.assertEqual([p['name'] for p in contracts[CHECK]['params']], ['frame', 'id'])
        self.assertEqual(contracts[NEXT]['return_keys'], ['id'])
        self.assertEqual(contracts[CHECK]['return_type'], 'void')
        self.assertEqual(contracts[CHECK]['return_keys'], [])
        self.assertFalse('source_entity_group_check_next_id_state_result' in schemas)
        for name in ['source_entity_group_next_id_state_input', 'source_entity_group_check_next_id_state_input']:
            self.assertEqual(schemas[name]['keys']['frame']['schema'], 'source_entity_group_static_frame')
            self.assertIn('shared', schemas[name]['keys']['frame']['rule'])
        last = schemas['source_entity_group_static_frame']['keys']['lastId']
        self.assertEqual(last['type'], 'int')
        self.assertEqual(last['java_expr'], 'private static int lastId = 0;')
        self.assertIn('int32', last['rule'])
        self.assertIn('wrap', schemas['source_entity_group_check_next_id_state_input']['keys']['id']['rule'])
        output = schemas['source_entity_group_next_id_state_result']['keys']['id']
        self.assertEqual(output['java_expr'], 'return lastId++;')
        self.assertIn('before', output['rule'])
        runtime = (ROOT / 'godot-mindustry/src/game/SourceEntityGroupState.gd').read_text(encoding='utf-8')
        self.assertIn('static func source_entity_group_check_next_id_state(frame: Dictionary, id: int) -> void:', runtime)
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08EntityGroupIdCounterProof.gd').read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_entity_group_id_counter(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EntityGroupIdCounterProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ENTITY_GROUP_ID_COUNTER_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for key in PROOF_KEYS:
            self.assertTrue(payloads[0][key], payloads[0])


if __name__ == '__main__':
    unittest.main()
