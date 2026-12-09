import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadCommandProof.gd'

PROOF_KEYS = ['command_255_is_null', 'command_value_is_name', 'command_is_variant', 'command_returns_one_key_envelope', 'command_result_has_command_key', 'command_deterministic', 'command_stateless_across_calls', 'command_255_distinct_from_valid']

EXPECTED_EXPRS = ['    public static @Nullable UnitCommand readCommand(Reads read){', '        int val = read.ub();', '        return val == 255 ? null : content.unitCommand(val);', 'public class TypeIO{']


class C08TypeIoReadCommandTests(unittest.TestCase):
    def test_c08_type_io_read_command_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readCommand(Reads) (TypeIO.java:417-420) is one of
        # the six bundled TypeIO read-decode
        # methods of N2622 (batch C8-29 SLOT-B1,
        # Tier B). Frame: the GD function receives
        # the values the Java Reads stream would
        # have produced, already read -- there is
        # no stream in GD.
        self.assertIn(
            'TypeIO.readCommand(Reads)',
            ledger['N2622']['java_method'],
        )
        for symbol_name in ['source_type_io_read_command_state_input.value', 'source_type_io_read_command_state_input.command_name', 'source_type_io_read_command_state_result.command']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2622']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_command_state',
            ledger['N2622']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadCommandProof',
            ledger['N2622']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_command_registration', 'test_all_c08_type_io_read_command_input_evidence_is_exact', 'test_type_io_read_command_state', 'test_reference_graph_and_actual_c08_type_io_read_command']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2622']['tests'])
        for symbol_name in ['source_type_io_read_command_state_input.value', 'source_type_io_read_command_state_input.command_name', 'source_type_io_read_command_state_result.command']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_command_state'))
        self.assertTrue(ledger['N2622']['deferred_exprs'])

    def test_all_c08_type_io_read_command_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_command_state_input.value', 'source_type_io_read_command_state_input.command_name', 'source_type_io_read_command_state_result.command']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_command_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2622']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_command_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readCommand(Reads) (TypeIO.java:417-420):
        # the GD function follows the frame of the
        # C8-29 SLOT-B1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (417 -> 1221).
        self.assertIn('static func source_type_io_read_command_state(value: int, command_name: Variant) -> Dictionary:', type_io_state)
        self.assertIn('return {"command": null if value == 255 else command_name}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_command_state'), type_io_state.index('static func source_type_io_read_stance_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_command(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadCommandProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_COMMAND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
