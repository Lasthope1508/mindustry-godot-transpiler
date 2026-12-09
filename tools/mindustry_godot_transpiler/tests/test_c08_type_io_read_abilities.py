import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadAbilitiesProof.gd'

PROOF_KEYS = ['abilities_skip_is_empty', 'abilities_zero_is_empty', 'abilities_is_array', 'abilities_returns_one_key_envelope', 'abilities_result_has_abilities_key', 'abilities_deterministic', 'abilities_stateless_across_calls', 'abilities_same_result_any_length']

EXPECTED_EXPRS = ['    public static Ability[] readAbilities(Reads read){', '        read.skip(read.b());', '        return noAbilities;', 'public class TypeIO{']


class C08TypeIoReadAbilitiesTests(unittest.TestCase):
    def test_c08_type_io_read_abilities_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readAbilities(Reads) (TypeIO.java:341-344)
        # is one of the six bundled TypeIO plan/mount
        # decodes of N2654 (batch C8-35 SLOT-B3, Tier B).
        # Frame: the GD function receives the already-read
        # byte length (the number of bytes the Java skip
        # consumes) and always returns the empty
        # noAbilities array -- the skipped bytes are
        # never decoded.
        self.assertIn(
            'TypeIO.readAbilities(Reads)',
            ledger['N2654']['java_method'],
        )
        for symbol_name in ['source_type_io_read_abilities_state_input.length', 'source_type_io_read_abilities_state_result.abilities']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2654']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_abilities_state',
            ledger['N2654']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadAbilitiesProof',
            ledger['N2654']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_abilities_registration', 'test_all_c08_type_io_read_abilities_input_evidence_is_exact', 'test_type_io_read_abilities_state', 'test_reference_graph_and_actual_c08_type_io_read_abilities']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2654']['tests'])
        for symbol_name in ['source_type_io_read_abilities_state_input.length', 'source_type_io_read_abilities_state_result.abilities']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_abilities_state'))
        self.assertTrue(ledger['N2654']['deferred_exprs'])

    def test_all_c08_type_io_read_abilities_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_abilities_state_input.length', 'source_type_io_read_abilities_state_result.abilities']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_abilities_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2654']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_abilities_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readAbilities(Reads) (TypeIO.java:341-344):
        # the GD function follows the frame of the
        # C8-30 SLOT-B3 draft: precomputed skip length
        # in, empty abilities envelope out. Function
        # order in the GD file follows the Java order
        # (315 readAbilities array -> 341 readAbilities
        # -> 417 readCommand).
        self.assertIn('static func source_type_io_read_abilities_state(length: int) -> Dictionary:', type_io_state)
        self.assertIn('return {"abilities": []}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_abilities_array_state'), type_io_state.index('static func source_type_io_read_abilities_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_abilities_state'), type_io_state.index('static func source_type_io_read_command_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_abilities(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadAbilitiesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_ABILITIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
