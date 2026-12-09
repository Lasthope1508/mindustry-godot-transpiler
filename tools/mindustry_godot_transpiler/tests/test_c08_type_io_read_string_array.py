import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadStringArrayProof.gd'

PROOF_KEYS = ['string_array_value_is_array', 'string_array_empty_is_empty', 'string_array_is_array', 'string_array_returns_one_key_envelope', 'string_array_result_has_strings_key', 'string_array_deterministic', 'string_array_stateless_across_calls', 'string_array_null_cell_kept']

EXPECTED_EXPRS = ['    public static String[][] readStringArray(Reads read){', '        int rows = read.ub();', '            strings[i][j] = readString(read);', '        return strings;', 'public class TypeIO{']


class C08TypeIoReadStringArrayTests(unittest.TestCase):
    def test_c08_type_io_read_string_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readStringArray(Reads) (TypeIO.java:1259-1271)
        # is one of the six bundled TypeIO primitive
        # decodes of N2652 (batch C8-35 SLOT-B1, Tier B).
        # Frame: the GD function receives the already-read
        # row count and the fully decoded 2D string array
        # the Java Reads stream would have produced, already
        # read -- there is no stream in GD. Each cell is a
        # readString(Reads) result of this same slice, so a
        # null cell is a legitimate value, not an error.
        # The readTraceInfo precedent (N2611) does the same:
        # its Java body calls readString three times, yet
        # the GD function takes ip/uuid/locale precomputed.
        self.assertIn(
            'TypeIO.readStringArray(Reads)',
            ledger['N2652']['java_method'],
        )
        for symbol_name in ['source_type_io_read_string_array_state_input.rows', 'source_type_io_read_string_array_state_input.strings', 'source_type_io_read_string_array_state_result.strings']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2652']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_string_array_state',
            ledger['N2652']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadStringArrayProof',
            ledger['N2652']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_string_array_registration', 'test_all_c08_type_io_read_string_array_input_evidence_is_exact', 'test_type_io_read_string_array_state', 'test_reference_graph_and_actual_c08_type_io_read_string_array']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2652']['tests'])
        for symbol_name in ['source_type_io_read_string_array_state_input.rows', 'source_type_io_read_string_array_state_input.strings', 'source_type_io_read_string_array_state_result.strings']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_string_array_state'))
        self.assertTrue(ledger['N2652']['deferred_exprs'])

    def test_all_c08_type_io_read_string_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_string_array_state_input.rows', 'source_type_io_read_string_array_state_input.strings', 'source_type_io_read_string_array_state_result.strings']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_string_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2652']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_string_array_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readStringArray(Reads) (TypeIO.java:1259-1271):
        # the GD function follows the frame of the
        # C8-30 SLOT-B1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (1221 readTraceInfo -> 1259
        # readStringArray -> 1328 BuildingBox).
        self.assertIn('static func source_type_io_read_string_array_state(rows: int, strings: Array) -> Dictionary:', type_io_state)
        self.assertIn('return {"strings": strings}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_trace_info_state'), type_io_state.index('static func source_type_io_read_string_array_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_string_array_state'), type_io_state.index('static func source_building_box_to_string_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_string_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadStringArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_STRING_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
