import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadMountsProof.gd'

PROOF_KEYS = ['mounts_skip_is_empty', 'mounts_zero_is_empty', 'mounts_is_array', 'mounts_returns_one_key_envelope', 'mounts_result_has_mounts_key', 'mounts_deterministic', 'mounts_stateless_across_calls', 'mounts_same_result_any_length']

EXPECTED_EXPRS = ['    public static WeaponMount[] readMounts(Reads read){', '        read.skip(read.b() * (1 + 4 + 4));', '        return noMounts;', 'public class TypeIO{']


class C08TypeIoReadMountsTests(unittest.TestCase):
    def test_c08_type_io_read_mounts_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readMounts(Reads) (TypeIO.java:309-313)
        # is one of the six bundled TypeIO plan/mount
        # decodes of N2654 (batch C8-35 SLOT-B3, Tier B).
        # Frame: the GD function receives the already-read
        # byte length (the Java skip consumes length * 9
        # bytes: 1 state byte + 4 + 4 aim floats per
        # mount) and always returns the empty noMounts
        # array -- the skipped bytes are never decoded.
        self.assertIn(
            'TypeIO.readMounts(Reads)',
            ledger['N2654']['java_method'],
        )
        for symbol_name in ['source_type_io_read_mounts_state_input.length', 'source_type_io_read_mounts_state_result.mounts']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2654']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_mounts_state',
            ledger['N2654']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadMountsProof',
            ledger['N2654']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_mounts_registration', 'test_all_c08_type_io_read_mounts_input_evidence_is_exact', 'test_type_io_read_mounts_state', 'test_reference_graph_and_actual_c08_type_io_read_mounts']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2654']['tests'])
        for symbol_name in ['source_type_io_read_mounts_state_input.length', 'source_type_io_read_mounts_state_result.mounts']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_mounts_state'))
        self.assertTrue(ledger['N2654']['deferred_exprs'])

    def test_all_c08_type_io_read_mounts_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_mounts_state_input.length', 'source_type_io_read_mounts_state_result.mounts']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_mounts_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2654']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_mounts_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readMounts(Reads) (TypeIO.java:309-313):
        # the GD function follows the frame of the
        # C8-30 SLOT-B3 draft: precomputed skip length
        # in, empty mounts envelope out. Function order
        # in the GD file follows the Java order (288
        # readMounts array -> 309 readMounts -> 315
        # readAbilities array).
        self.assertIn('static func source_type_io_read_mounts_state(length: int) -> Dictionary:', type_io_state)
        self.assertIn('return {"mounts": []}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_mounts_array_state'), type_io_state.index('static func source_type_io_read_mounts_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_mounts_state'), type_io_state.index('static func source_type_io_read_abilities_array_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_mounts(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadMountsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_MOUNTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
