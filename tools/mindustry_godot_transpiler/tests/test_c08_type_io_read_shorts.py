import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadShortsProof.gd'

PROOF_KEYS = ['shorts_value_is_array', 'shorts_empty_is_empty', 'shorts_is_array', 'shorts_returns_one_key_envelope', 'shorts_result_has_shorts_key', 'shorts_deterministic', 'shorts_stateless_across_calls', 'shorts_bounds_kept']

EXPECTED_EXPRS = ['    public static short[] readShorts(Reads read){', '        short length = read.s();', '        short[] out = new short[length];', '        return out;', 'public class TypeIO{']


class C08TypeIoReadShortsTests(unittest.TestCase):
    def test_c08_type_io_read_shorts_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readShorts(Reads) (TypeIO.java:1199-1206) is
        # one of the six bundled TypeIO primitive decodes
        # of N2652 (batch C8-35 SLOT-B1, Tier B).
        # Frame: the GD function receives the already-read
        # short length and the shorts the Java Reads stream
        # would have produced (one read.s() per slot),
        # already read -- there is no stream in GD.
        # GD int is 64-bit; frame values stay inside the
        # Java int16 range (-32768..32767).
        self.assertIn(
            'TypeIO.readShorts(Reads)',
            ledger['N2652']['java_method'],
        )
        for symbol_name in ['source_type_io_read_shorts_state_input.length', 'source_type_io_read_shorts_state_input.shorts', 'source_type_io_read_shorts_state_result.shorts']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2652']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_shorts_state',
            ledger['N2652']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadShortsProof',
            ledger['N2652']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_shorts_registration', 'test_all_c08_type_io_read_shorts_input_evidence_is_exact', 'test_type_io_read_shorts_state', 'test_reference_graph_and_actual_c08_type_io_read_shorts']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2652']['tests'])
        for symbol_name in ['source_type_io_read_shorts_state_input.length', 'source_type_io_read_shorts_state_input.shorts', 'source_type_io_read_shorts_state_result.shorts']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_shorts_state'))
        self.assertTrue(ledger['N2652']['deferred_exprs'])

    def test_all_c08_type_io_read_shorts_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_shorts_state_input.length', 'source_type_io_read_shorts_state_input.shorts', 'source_type_io_read_shorts_state_result.shorts']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_shorts_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2652']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_shorts_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readShorts(Reads) (TypeIO.java:1199-1206):
        # the GD function follows the frame of the
        # C8-30 SLOT-B1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (1183 readInts -> 1199 readShorts
        # -> 1221 readTraceInfo).
        self.assertIn('static func source_type_io_read_shorts_state(length: int, shorts: Array) -> Dictionary:', type_io_state)
        self.assertIn('return {"shorts": shorts}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_ints_state'), type_io_state.index('static func source_type_io_read_shorts_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_shorts_state'), type_io_state.index('static func source_type_io_read_trace_info_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_shorts(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadShortsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_SHORTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
