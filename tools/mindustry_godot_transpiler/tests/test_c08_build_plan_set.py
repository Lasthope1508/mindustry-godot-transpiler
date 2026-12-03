import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
SLICE = 'N3003'
OWNER = 'SourceBuildPlanState.source_build_plan_set_state'
PROOF_KEYS = [
    'set_updates_coordinates', 'set_clears_breaking', 'set_returns_receiver_identity',
    'set_assigns_selected_block_identity', 'set_does_not_mutate_selected_block',
    'set_uses_selected_not_old_block_flags', 'null_block_retains_rotation',
    'null_block_clears_block_without_property_reads', 'set_all_four_flag_combinations',
    'set_negative_and_greater_than_three_rotation', 'set_preserves_all_seven_fields',
    'set_preserves_config_and_extension_identity', 'set_repeated_calls_reuse_receiver',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08BuildPlanSetTests(unittest.TestCase):
    def test_c08_build_plan_set_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue(SLICE in ledger, 'BuildPlan.set slice has not been registered')
        entry = ledger[SLICE]
        self.assertEqual(entry['java_source'], 'core/src/mindustry/entities/units/BuildPlan.java')
        self.assertEqual(entry['java_method'], 'BuildPlan.set(int x, int y, int rotation, Block block)')
        self.assertEqual(entry['godot_owner'], OWNER)
        self.assertEqual(entry['runtime_proof'], '/root/C08BuildPlanSetProof')
        symbols = read('source_symbol_registry.json', 'symbols')
        self.assertTrue(all(symbols[k]['godot_owner'] == OWNER for k in entry['source_symbols']))
        self.assertTrue(entry['deferred_exprs'])

    def test_all_c08_build_plan_set_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue(SLICE in ledger, 'BuildPlan.set evidence is absent')
        entry = ledger[SLICE]
        source = (ROOT / 'mindustry-upstream' / entry['java_source']).read_text(encoding='utf-8')
        for expr in entry['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, source)
        symbols = read('source_symbol_registry.json', 'symbols')
        for key in entry['source_symbols']:
            with self.subTest(symbol=key):
                meta = symbols[key]
                self.assertIn(meta['java_expr'], (ROOT / 'mindustry-upstream' / meta['java_source']).read_text(encoding='utf-8'))

    def test_build_plan_set_nullable_block_and_existing_frame_contract(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        self.assertTrue(OWNER in contracts, 'BuildPlan.set contract is absent')
        contract = contracts[OWNER]
        self.assertEqual([p['name'] for p in contract['params']], ['frame', 'x', 'y', 'rotation', 'block'])
        self.assertEqual(contract['return_keys'], ['plan'])
        inputs = schemas['source_build_plan_set_state_input']['keys']
        output = schemas['source_build_plan_set_state_result']['keys']['plan']
        self.assertEqual(inputs['frame']['schema'], 'source_build_plan_frame')
        self.assertEqual(output['schema'], 'source_build_plan_frame')
        self.assertIn('existing', inputs['frame']['rule'])
        self.assertIn('copy', inputs['frame']['rule'])
        self.assertEqual(inputs['block']['type'], 'Variant')
        self.assertEqual(inputs['block']['schema'], 'source_build_plan_set_block_projection')
        self.assertIn('null', inputs['block']['rule'])
        projection = schemas[inputs['block']['schema']]['keys']
        self.assertEqual(set(projection), {'rotate', 'lockRotation'})
        self.assertEqual(projection['rotate']['alias_of'], 'block_plan_rotation.rotate')
        self.assertEqual(projection['lockRotation']['alias_of'], 'block_plan_rotation.lock_rotation')
        self.assertEqual(output['java_expr'], 'return this;')
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08BuildPlanSetProof.gd').read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_build_plan_set(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BuildPlanSetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUILD_PLAN_SET_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for key in PROOF_KEYS:
            self.assertTrue(payloads[0][key], payloads[0])


if __name__ == '__main__':
    unittest.main()
