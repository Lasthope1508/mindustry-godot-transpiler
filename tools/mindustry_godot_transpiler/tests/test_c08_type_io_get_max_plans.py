import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOGetMaxPlansProof.gd'

PROOF_KEYS = ['used_empty_is_zero', 'used_caps_at_max_synced', 'used_counts_byte_and_string_config', 'used_stops_over_500', 'used_returns_one_key_envelope', 'used_result_has_used_key', 'used_deterministic', 'used_stateless_across_calls']

EXPECTED_EXPRS = ['    public static int getMaxPlans(Queue<BuildPlan> plans){', '        int used = Math.min(plans.size, maxSyncedPlans);', '                totalLength += b.length;', '                totalLength += b.length();', '                used = i + 1;', '        return used;', 'public class TypeIO{']


class C08TypeIoGetMaxPlansTests(unittest.TestCase):
    def test_c08_type_io_get_max_plans_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.getMaxPlans(Queue) (TypeIO.java:474-497)
        # is one of the four bundled io misc decodes of
        # N2655 (batch C8-35 SLOT-B4, Tier B).
        # Frame: the plan count, the maxSyncedPlans cap
        # (TypeIO.java:40, 20) and the per-plan config
        # descriptors are precomputed -- there is no live
        # BuildPlan queue in GD. GD replicates the loop:
        # byte[]/String configs add their length, and
        # the loop stops (used = i + 1) once the total
        # passes 500.
        self.assertIn(
            'TypeIO.getMaxPlans(Queue)',
            ledger['N2655']['java_method'],
        )
        for symbol_name in ['source_type_io_get_max_plans_state_input.plan_count', 'source_type_io_get_max_plans_state_input.max_synced_plans', 'source_type_io_get_max_plans_state_input.configs', 'source_type_io_get_max_plans_state_result.used']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2655']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_get_max_plans_state',
            ledger['N2655']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOGetMaxPlansProof',
            ledger['N2655']['runtime_proof'],
        )
        for name in ['test_c08_type_io_get_max_plans_registration', 'test_all_c08_type_io_get_max_plans_input_evidence_is_exact', 'test_type_io_get_max_plans_state', 'test_reference_graph_and_actual_c08_type_io_get_max_plans']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2655']['tests'])
        for symbol_name in ['source_type_io_get_max_plans_state_input.plan_count', 'source_type_io_get_max_plans_state_input.max_synced_plans', 'source_type_io_get_max_plans_state_input.configs', 'source_type_io_get_max_plans_state_result.used']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_get_max_plans_state'))
        self.assertTrue(ledger['N2655']['deferred_exprs'])

    def test_all_c08_type_io_get_max_plans_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_get_max_plans_state_input.plan_count', 'source_type_io_get_max_plans_state_input.max_synced_plans', 'source_type_io_get_max_plans_state_input.configs', 'source_type_io_get_max_plans_state_result.used']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_get_max_plans_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2655']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_get_max_plans_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.getMaxPlans(Queue) (TypeIO.java:474-497):
        # the GD function follows the frame of the
        # C8-30 SLOT-B4 draft: precomputed plan count,
        # maxSyncedPlans cap and config descriptors in,
        # the used count out. Function order in the GD
        # file follows the Java order (468 readBlock ->
        # 474 getMaxPlans -> 621 readClientPlans).
        self.assertIn('static func source_type_io_get_max_plans_state(plan_count: int, max_synced_plans: int, configs: Array) -> Dictionary:', type_io_state)
        self.assertIn('var used: int = mini(plan_count, max_synced_plans)', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_block_state'), type_io_state.index('static func source_type_io_get_max_plans_state'))
        self.assertLess(type_io_state.index('static func source_type_io_get_max_plans_state'), type_io_state.index('static func source_type_io_read_client_plans_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_get_max_plans(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOGetMaxPlansProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_GET_MAX_PLANS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
