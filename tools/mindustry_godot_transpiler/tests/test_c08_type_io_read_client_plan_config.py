import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadClientPlanConfigProof.gd'

PROOF_KEYS = ['client_plan_config_null_is_null', 'client_plan_config_int_is_int', 'client_plan_config_content_is_name', 'client_plan_config_bool_is_bool', 'client_plan_config_unknown_is_error', 'client_plan_config_returns_two_key_envelope', 'client_plan_config_deterministic', 'client_plan_config_stateless_across_calls']

EXPECTED_EXPRS = ['    static @Nullable Object readClientPlanConfig(Reads read){', '        byte type = read.b();', '        return switch(type){', '            case 0 -> null;', '            case 1 -> read.i();', '            case 2 -> read.l();', '            case 3 -> read.f();', '            case 5 -> content.getByID(ContentType.all[read.b()], read.s());', '            case 10 -> read.bool();', '            case 11 -> read.d();', '            default -> throw new IllegalArgumentException("Unknown plan config object type: " + type);', 'public class TypeIO{']


class C08TypeIoReadClientPlanConfigTests(unittest.TestCase):
    def test_c08_type_io_read_client_plan_config_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readClientPlanConfig(Reads) (TypeIO.java:643-655)
        # is one of the six bundled TypeIO plan/mount
        # decodes of N2654 (batch C8-35 SLOT-B3, Tier B).
        # Frame: the GD function receives the already-read
        # type byte and the precomputed resolved value for
        # that branch (the nested readXxx calls and the
        # content.getByID callee are NOT ported); the
        # unknown-type branch is an error envelope, not
        # a throw (GD has no Java throw).
        self.assertIn(
            'TypeIO.readClientPlanConfig(Reads)',
            ledger['N2654']['java_method'],
        )
        for symbol_name in ['source_type_io_read_client_plan_config_state_input.type', 'source_type_io_read_client_plan_config_state_input.value', 'source_type_io_read_client_plan_config_state_result.config', 'source_type_io_read_client_plan_config_state_result.error']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2654']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_client_plan_config_state',
            ledger['N2654']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadClientPlanConfigProof',
            ledger['N2654']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_client_plan_config_registration', 'test_all_c08_type_io_read_client_plan_config_input_evidence_is_exact', 'test_type_io_read_client_plan_config_state', 'test_reference_graph_and_actual_c08_type_io_read_client_plan_config']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2654']['tests'])
        for symbol_name in ['source_type_io_read_client_plan_config_state_input.type', 'source_type_io_read_client_plan_config_state_input.value', 'source_type_io_read_client_plan_config_state_result.config', 'source_type_io_read_client_plan_config_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_client_plan_config_state'))
        self.assertTrue(ledger['N2654']['deferred_exprs'])

    def test_all_c08_type_io_read_client_plan_config_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_client_plan_config_state_input.type', 'source_type_io_read_client_plan_config_state_input.value', 'source_type_io_read_client_plan_config_state_result.config', 'source_type_io_read_client_plan_config_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_client_plan_config_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2654']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_client_plan_config_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readClientPlanConfig(Reads) (TypeIO.java:643-655):
        # the GD function follows the frame of the
        # C8-30 SLOT-B3 draft: precomputed type byte +
        # resolved value in, config envelope out. The
        # switch-expression return (rl=645) spans
        # multiple lines; the pair test uses that line.
        # Function order in the GD file follows the Java
        # order (621 readClientPlans -> 643
        # readClientPlanConfig -> 658
        # validClientPlanConfig).
        self.assertIn('static func source_type_io_read_client_plan_config_state(type: int, value: Variant) -> Dictionary:', type_io_state)
        self.assertIn('return {"config": null if type == 0 else value, "error": null}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_client_plans_state'), type_io_state.index('static func source_type_io_read_client_plan_config_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_client_plan_config_state'), type_io_state.index('static func source_type_io_valid_client_plan_config_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_client_plan_config(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadClientPlanConfigProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_CLIENT_PLAN_CONFIG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
