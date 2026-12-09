import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadIntSeqProof.gd'

PROOF_KEYS = ['int_seq_value_is_array', 'int_seq_empty_is_empty', 'int_seq_has_size_and_items', 'int_seq_returns_two_key_envelope', 'int_seq_result_has_items_key', 'int_seq_deterministic', 'int_seq_stateless_across_calls', 'int_seq_size_matches_items']

EXPECTED_EXPRS = ['    public static IntSeq readIntSeq(Reads read){', '        int size = read.i();', '            result.items[i] = read.i();', '        result.size = size;', '        return result;', 'public class TypeIO{']


class C08TypeIoReadIntSeqTests(unittest.TestCase):
    def test_c08_type_io_read_int_seq_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readIntSeq(Reads) (TypeIO.java:1063-1071)
        # is one of the six bundled TypeIO composite
        # decodes of N2653 (batch C8-35 SLOT-B2, Tier B).
        # Frame: the GD function receives the already-read
        # int size and the fully decoded int array the
        # Reads stream would have produced, already read
        # -- there is no stream in GD. Java builds a fresh
        # IntSeq of that size, fills items, sets size;
        # the GD result carries both size and items.
        self.assertIn(
            'TypeIO.readIntSeq(Reads)',
            ledger['N2653']['java_method'],
        )
        for symbol_name in ['source_type_io_read_int_seq_state_input.size', 'source_type_io_read_int_seq_state_input.items', 'source_type_io_read_int_seq_state_result.size', 'source_type_io_read_int_seq_state_result.items']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2653']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_int_seq_state',
            ledger['N2653']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadIntSeqProof',
            ledger['N2653']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_int_seq_registration', 'test_all_c08_type_io_read_int_seq_input_evidence_is_exact', 'test_type_io_read_int_seq_state', 'test_reference_graph_and_actual_c08_type_io_read_int_seq']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2653']['tests'])
        for symbol_name in ['source_type_io_read_int_seq_state_input.size', 'source_type_io_read_int_seq_state_input.items', 'source_type_io_read_int_seq_state_result.size', 'source_type_io_read_int_seq_state_result.items']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_int_seq_state'))
        self.assertTrue(ledger['N2653']['deferred_exprs'])

    def test_all_c08_type_io_read_int_seq_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_int_seq_state_input.size', 'source_type_io_read_int_seq_state_input.items', 'source_type_io_read_int_seq_state_result.size', 'source_type_io_read_int_seq_state_result.items']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_int_seq_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2653']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_int_seq_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readIntSeq(Reads) (TypeIO.java:1063-1071):
        # the GD function follows the frame of the
        # C8-30 SLOT-B2 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (1052 readColorColor -> 1063
        # readIntSeq -> 1078 readContent).
        self.assertIn('static func source_type_io_read_int_seq_state(size: int, items: Array) -> Dictionary:', type_io_state)
        self.assertIn('return {"size": size, "items": items}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_color_color_state'), type_io_state.index('static func source_type_io_read_int_seq_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_int_seq_state'), type_io_state.index('static func source_type_io_read_content_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_int_seq(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadIntSeqProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_INT_SEQ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
