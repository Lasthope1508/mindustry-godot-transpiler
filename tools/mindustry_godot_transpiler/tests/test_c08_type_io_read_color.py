import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadColorProof.gd'

PROOF_KEYS = [
    'color_r_decodes_high_byte',
    'color_g_decodes_second_byte',
    'color_b_decodes_third_byte',
    'color_a_decodes_low_byte',
    'color_channels_are_floats',
    'color_returns_four_key_envelope',
    'color_deterministic',
    'color_not_null',
]

EXPECTED_EXPRS = [
    '    public static Color readColor(Reads read){',
    '        return new Color(read.i());',
    'public class TypeIO{',
]


class C08TypeIoReadColorTests(unittest.TestCase):
    def test_c08_type_io_read_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readColor(Reads) (TypeIO.java:1048-1049) is one of
        # the thirteen bundled TypeIO read-decode
        # delegates of N2611 (batch C8-27 SLOT-A1,
        # Tier A). Frame: the GD function receives
        # the values the Java Reads stream would
        # have produced, already read -- there is
        # no stream in GD.
        self.assertIn(
            'TypeIO.readColor(Reads)',
            ledger['N2611']['java_method'],
        )
        for symbol_name in [
            'source_type_io_read_color_state_input.rgba',
            'source_type_io_read_color_state_result.r',
            'source_type_io_read_color_state_result.g',
            'source_type_io_read_color_state_result.b',
            'source_type_io_read_color_state_result.a',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2611']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_color_state',
            ledger['N2611']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadColorProof',
            ledger['N2611']['runtime_proof'],
        )
        for name in [
            'test_c08_type_io_read_color_registration',
            'test_all_c08_type_io_read_color_input_evidence_is_exact',
            'test_type_io_read_color_state',
            'test_reference_graph_and_actual_c08_type_io_read_color',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2611']['tests'])
        for symbol_name in [
            'source_type_io_read_color_state_input.rgba',
            'source_type_io_read_color_state_result.r',
            'source_type_io_read_color_state_result.g',
            'source_type_io_read_color_state_result.b',
            'source_type_io_read_color_state_result.a',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_color_state'))
        self.assertTrue(ledger['N2611']['deferred_exprs'])

    def test_all_c08_type_io_read_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_type_io_read_color_state_input.rgba',
            'source_type_io_read_color_state_result.r',
            'source_type_io_read_color_state_result.g',
            'source_type_io_read_color_state_result.b',
            'source_type_io_read_color_state_result.a',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2611']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_color_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readColor(Reads) (TypeIO.java:1048-1049):
        # the GD function follows the frame of the
        # C8-27 SLOT-A1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (909 -> 1221).
        self.assertIn('static func source_type_io_read_color_state(rgba: int) -> Dictionary:', type_io_state)
        self.assertIn('float((rgba >> 24) & 0xff) / 255.0', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_effect_state'), type_io_state.index('static func source_type_io_read_color_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_color_state'), type_io_state.index('static func source_type_io_read_color_color_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
