import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
PROOF_KEYS = [
    'same_pos_equal_coordinates_only', 'same_pos_x_difference',
    'same_pos_y_difference', 'same_pos_signed_coordinates',
    'copy_preserves_nine_assigned_fields', 'copy_new_top_level_identity',
    'copy_block_reference_shared', 'copy_config_reference_shared',
    'copy_source_values_unchanged', 'copy_omitted_flags_use_new_defaults',
    'copy_ignores_unknown_frame_keys', 'copy_zero_false_null_values',
    'copy_top_level_mutation_isolated',
]
OWNERS = [
    'SourceBuildPlanState.source_build_plan_same_pos_state',
    'SourceBuildPlanState.source_build_plan_copy_state',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08BuildPlanCopyTests(unittest.TestCase):
    def test_c08_build_plan_copy_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3000' in ledger, 'N3000 BuildPlan bundle has not been registered')
        entry = ledger['N3000']
        self.assertEqual(entry['java_source'], 'core/src/mindustry/entities/units/BuildPlan.java')
        self.assertEqual(entry['java_method'], 'BuildPlan.samePos(BuildPlan other)/BuildPlan.copy()')
        self.assertEqual(entry['godot_owner'], OWNERS[0])
        self.assertEqual(entry['runtime_proof'], '/root/C08BuildPlanCopyProof')
        symbols = read('source_symbol_registry.json', 'symbols')
        self.assertEqual({symbols[k]['godot_owner'] for k in entry['source_symbols']}, set(OWNERS))
        self.assertTrue(entry['deferred_exprs'])
        self.assertTrue((ROOT / 'godot-mindustry/src/game/SourceBuildPlanState.gd').is_file())

    def test_all_c08_build_plan_copy_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3000' in ledger, 'N3000 evidence has not been registered')
        symbols = read('source_symbol_registry.json', 'symbols')
        source = (ROOT / 'mindustry-upstream' / ledger['N3000']['java_source']).read_text(encoding='utf-8')
        for expr in ledger['N3000']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, source)
        for key in ledger['N3000']['source_symbols']:
            with self.subTest(symbol=key):
                symbol = symbols[key]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))

    def test_build_plan_copy_contracts_register_shallow_shape(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        self.assertTrue(all(owner in contracts for owner in OWNERS), 'BuildPlan contracts are absent')
        self.assertEqual(contracts[OWNERS[0]]['return_keys'], ['same_pos'])
        self.assertEqual(contracts[OWNERS[1]]['return_keys'], ['copy'])
        self.assertEqual([p['name'] for p in contracts[OWNERS[0]]['params']], ['frame', 'other'])
        self.assertEqual([p['name'] for p in contracts[OWNERS[1]]['params']], ['frame'])
        same_inputs = schemas['source_build_plan_same_pos_state_input']['keys']
        copy_inputs = schemas['source_build_plan_copy_state_input']['keys']
        copy_outputs = schemas['source_build_plan_copy_state_result']['keys']
        # Each helper's accepted projection must match the keys it actually
        # reads; the new copied instance carries a separate twelve-field shape.
        self.assertEqual(same_inputs['frame']['schema'], 'source_build_plan_coordinates')
        self.assertEqual(same_inputs['other']['schema'], 'source_build_plan_coordinates')
        self.assertEqual(copy_inputs['frame']['schema'], 'source_build_plan_copy_input_frame')
        self.assertEqual(copy_outputs['copy']['schema'], 'source_build_plan_frame')
        self.assertEqual(set(schemas['source_build_plan_coordinates']['keys']), {'x', 'y'})
        self.assertEqual(set(schemas['source_build_plan_copy_input_frame']['keys']), {'x', 'y', 'rotation', 'block', 'breaking', 'config', 'progress', 'initialized', 'animScale'})
        self.assertEqual(contracts[OWNERS[0]]['params'][0]['schema'], 'source_build_plan_same_pos_state_input.frame')
        self.assertEqual(contracts[OWNERS[0]]['params'][1]['schema'], 'source_build_plan_same_pos_state_input.other')
        self.assertEqual(contracts[OWNERS[1]]['params'][0]['schema'], 'source_build_plan_copy_state_input.frame')
        fields = schemas['source_build_plan_frame']['keys']
        self.assertEqual(set(fields), {'x', 'y', 'rotation', 'block', 'breaking', 'config', 'progress', 'initialized', 'stuck', 'cachedValid', 'worldContext', 'animScale'})
        self.assertEqual(fields['block']['type'], 'Variant')
        self.assertEqual(fields['config']['type'], 'Variant')
        self.assertIn('shared', fields['config']['rule'])
        self.assertIn('false', fields['stuck']['rule'])
        self.assertIn('true', fields['worldContext']['rule'])
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08BuildPlanCopyProof.gd').read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(proof_key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_build_plan_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BuildPlanCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUILD_PLAN_COPY_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for key in PROOF_KEYS:
            with self.subTest(proof_key=key):
                self.assertTrue(payloads[0][key], payloads[0])


if __name__ == '__main__':
    unittest.main()
