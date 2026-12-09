import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadStringDataProof.gd'

PROOF_KEYS = ['string_minus_one_is_null', 'string_bytes_decode', 'string_is_variant', 'string_returns_one_key_envelope', 'string_result_has_string_key', 'string_deterministic', 'string_stateless_across_calls', 'string_zero_length_is_empty']

EXPECTED_EXPRS = ['    public static String readStringData(DataInput buffer) throws IOException{', '        short slength = buffer.readShort();', '            byte[] bytes = new byte[slength];', '            buffer.readFully(bytes);', '            return new String(bytes, charset);', '            return null;', 'public class TypeIO{']


class C08TypeIoReadStringDataTests(unittest.TestCase):
    def test_c08_type_io_read_string_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readStringData(DataInput) (TypeIO.java:1283-1292)
        # is one of the four bundled io misc decodes of
        # N2655 (batch C8-35 SLOT-B4, Tier B).
        # Frame: the GD function receives the already-read
        # short length and the slength bytes the DataInput
        # would have produced, already read -- there is no
        # stream in GD. The -1 sentinel means null;
        # otherwise the bytes decode as UTF-8
        # (Vars.charset is UTF-8, Vars.java:75).
        self.assertIn(
            'TypeIO.readStringData(DataInput)',
            ledger['N2655']['java_method'],
        )
        for symbol_name in ['source_type_io_read_string_data_state_input.slength', 'source_type_io_read_string_data_state_input.bytes', 'source_type_io_read_string_data_state_result.string']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2655']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_string_data_state',
            ledger['N2655']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadStringDataProof',
            ledger['N2655']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_string_data_registration', 'test_all_c08_type_io_read_string_data_input_evidence_is_exact', 'test_type_io_read_string_data_state', 'test_reference_graph_and_actual_c08_type_io_read_string_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2655']['tests'])
        for symbol_name in ['source_type_io_read_string_data_state_input.slength', 'source_type_io_read_string_data_state_input.bytes', 'source_type_io_read_string_data_state_result.string']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_string_data_state'))
        self.assertTrue(ledger['N2655']['deferred_exprs'])

    def test_all_c08_type_io_read_string_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_string_data_state_input.slength', 'source_type_io_read_string_data_state_input.bytes', 'source_type_io_read_string_data_state_result.string']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_string_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2655']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_string_data_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readStringData(DataInput) (TypeIO.java:1283-1292):
        # the GD function follows the frame of the
        # C8-30 SLOT-B4 draft: precomputed read values
        # in, result envelope out. Function order in
        # the GD file follows the Java order (1259
        # readStringArray -> 1283 readStringData ->
        # 1328 BuildingBox).
        self.assertIn('static func source_type_io_read_string_data_state(slength: int, bytes: PackedByteArray) -> Dictionary:', type_io_state)
        self.assertIn('return {"string": null if slength == -1 else bytes.get_string_from_utf8()}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_string_array_state'), type_io_state.index('static func source_type_io_read_string_data_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_string_data_state'), type_io_state.index('static func source_building_box_to_string_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_string_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadStringDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_STRING_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
