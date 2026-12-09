import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadKickProof.gd'

PROOF_KEYS = ['kick_zero_is_kick', 'kick_five_is_recent_kick', 'kick_last_is_server_restarting', 'kick_is_string', 'kick_returns_one_key_envelope', 'kick_result_has_kick_reason_key', 'kick_deterministic', 'kick_stateless_across_calls']

EXPECTED_EXPRS = ['    public static KickReason readKick(Reads read){', '        return KickReason.all[read.b()];', 'public class TypeIO{']


class C08TypeIoReadKickTests(unittest.TestCase):
    def test_c08_type_io_read_kick_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readKick(Reads) (TypeIO.java:829-831) is one of
        # the six bundled TypeIO read-decode
        # methods of N2622 (batch C8-29 SLOT-B1,
        # Tier B). Frame: the GD function receives
        # the values the Java Reads stream would
        # have produced, already read -- there is
        # no stream in GD.
        self.assertIn(
            'TypeIO.readKick(Reads)',
            ledger['N2622']['java_method'],
        )
        for symbol_name in ['source_type_io_read_kick_state_input.value', 'source_type_io_read_kick_state_result.kick_reason']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2622']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_kick_state',
            ledger['N2622']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadKickProof',
            ledger['N2622']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_kick_registration', 'test_all_c08_type_io_read_kick_input_evidence_is_exact', 'test_type_io_read_kick_state', 'test_reference_graph_and_actual_c08_type_io_read_kick']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2622']['tests'])
        for symbol_name in ['source_type_io_read_kick_state_input.value', 'source_type_io_read_kick_state_result.kick_reason']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_kick_state'))
        self.assertTrue(ledger['N2622']['deferred_exprs'])

    def test_all_c08_type_io_read_kick_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_kick_state_input.value', 'source_type_io_read_kick_state_result.kick_reason']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_kick_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2622']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_kick_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readKick(Reads) (TypeIO.java:829-831):
        # the GD function follows the frame of the
        # C8-29 SLOT-B1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (417 -> 1221).
        self.assertIn('static func source_type_io_read_kick_state(value: int) -> Dictionary:', type_io_state)
        self.assertIn('return {"kick_reason": "KickReason." + names[value]}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_valid_client_plan_config_state'), type_io_state.index('static func source_type_io_read_kick_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_kick_state'), type_io_state.index('static func source_type_io_read_marker_control_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_kick(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadKickProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_KICK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
