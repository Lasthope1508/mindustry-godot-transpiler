import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadClientPlansProof.gd'

PROOF_KEYS = ['client_plans_zero_is_null', 'client_plans_too_many_is_error', 'client_plans_invalid_block_is_error', 'client_plans_valid_is_plans', 'client_plans_returns_two_key_envelope', 'client_plans_deterministic', 'client_plans_stateless_across_calls', 'client_plans_entries_have_config']

EXPECTED_EXPRS = ['    public static ClientBuildPlans readClientPlans(Reads read){', '        short amount = read.s();', '        if(amount == 0) return null;', '        if(amount > maxPlayerPreviewPlans) throw new RuntimeException("Too many plans: " + amount);', '            int x = read.us();', '            int y = read.us();', '            Block block = Vars.content.block(read.us());', '            if(block == null) throw new ArcRuntimeException("Invalid block ID in block plans! Client is likely using an incorrectly configured mod.");', '            int rotation = (block.rotate ? read.b() : 0);', '            Object config = readClientPlanConfig(read);', '            BuildPlan plan = new BuildPlan(x, y, rotation, block, config);', '        return result;', 'public class TypeIO{']


class C08TypeIoReadClientPlansTests(unittest.TestCase):
    def test_c08_type_io_read_client_plans_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readClientPlans(Reads) (TypeIO.java:621-641)
        # is one of the six bundled TypeIO plan/mount
        # decodes of N2654 (batch C8-35 SLOT-B3, Tier B).
        # Frame: the GD function receives the already-read
        # short amount, the maxPlayerPreviewPlans cap and
        # the fully decoded plan array the loop would have
        # built, already read -- there is no stream in GD.
        # Each entry is an {"x", "y", "block", "rotation",
        # "config"} dict; the block name and the config
        # value are the frame-resolved callee results
        # (content.block and readClientPlanConfig, the
        # latter ported in this same slice). The two
        # Java throws are error envelopes, not throws
        # (GD has no Java throw).
        self.assertIn(
            'TypeIO.readClientPlans(Reads)',
            ledger['N2654']['java_method'],
        )
        for symbol_name in ['source_type_io_read_client_plans_state_input.amount', 'source_type_io_read_client_plans_state_input.max_player_preview_plans', 'source_type_io_read_client_plans_state_input.plans', 'source_type_io_read_client_plans_state_result.plans', 'source_type_io_read_client_plans_state_result.error']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2654']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_client_plans_state',
            ledger['N2654']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadClientPlansProof',
            ledger['N2654']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_client_plans_registration', 'test_all_c08_type_io_read_client_plans_input_evidence_is_exact', 'test_type_io_read_client_plans_state', 'test_reference_graph_and_actual_c08_type_io_read_client_plans']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2654']['tests'])
        for symbol_name in ['source_type_io_read_client_plans_state_input.amount', 'source_type_io_read_client_plans_state_input.max_player_preview_plans', 'source_type_io_read_client_plans_state_input.plans', 'source_type_io_read_client_plans_state_result.plans', 'source_type_io_read_client_plans_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_client_plans_state'))
        self.assertTrue(ledger['N2654']['deferred_exprs'])

    def test_all_c08_type_io_read_client_plans_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_client_plans_state_input.amount', 'source_type_io_read_client_plans_state_input.max_player_preview_plans', 'source_type_io_read_client_plans_state_input.plans', 'source_type_io_read_client_plans_state_result.plans', 'source_type_io_read_client_plans_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_client_plans_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2654']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_client_plans_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readClientPlans(Reads) (TypeIO.java:621-641):
        # the GD function follows the frame of the
        # C8-30 SLOT-B3 draft: precomputed amount +
        # cap + plan array in, plans envelope out.
        # Function order in the GD file follows the
        # Java order (468 readBlock -> 621
        # readClientPlans -> 643 readClientPlanConfig).
        self.assertIn('static func source_type_io_read_client_plans_state(amount: int, max_player_preview_plans: int, plans: Array) -> Dictionary:', type_io_state)
        self.assertIn('return {"plans": plans, "error": null}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_block_state'), type_io_state.index('static func source_type_io_read_client_plans_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_client_plans_state'), type_io_state.index('static func source_type_io_read_client_plan_config_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_client_plans(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadClientPlansProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_CLIENT_PLANS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
