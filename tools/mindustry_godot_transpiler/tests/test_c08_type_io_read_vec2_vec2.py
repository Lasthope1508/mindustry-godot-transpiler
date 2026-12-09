import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadVec2Vec2Proof.gd'

PROOF_KEYS = [
    'vec2_vec2_x_is_read_value',
    'vec2_vec2_y_is_read_value',
    'vec2_vec2_ignores_base_components',
    'vec2_vec2_result_types_are_float',
    'vec2_vec2_returns_two_key_envelope',
    'vec2_vec2_deterministic',
    'vec2_vec2_stateless_across_calls',
    'vec2_vec2_not_null',
]

EXPECTED_EXPRS = [
    '    public static Vec2 readVec2(Reads read, Vec2 base){',
    '        return base.set(read.f(), read.f());',
    'public class TypeIO{',
]


class C08TypeIoReadVec2Vec2Tests(unittest.TestCase):
    def test_c08_type_io_read_vec2_vec2_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readVec2(Reads, Vec2) (TypeIO.java:909-910) is one of
        # the thirteen bundled TypeIO read-decode
        # delegates of N2611 (batch C8-27 SLOT-A1,
        # Tier A). Frame: the GD function receives
        # the values the Java Reads stream would
        # have produced, already read -- there is
        # no stream in GD.
        self.assertIn(
            'TypeIO.readVec2(Reads, Vec2)',
            ledger['N2611']['java_method'],
        )
        for symbol_name in [
            'source_type_io_read_vec2_vec2_state_input.base_x',
            'source_type_io_read_vec2_vec2_state_input.base_y',
            'source_type_io_read_vec2_vec2_state_input.fx',
            'source_type_io_read_vec2_vec2_state_input.fy',
            'source_type_io_read_vec2_vec2_state_result.x',
            'source_type_io_read_vec2_vec2_state_result.y',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2611']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_vec2_vec2_state',
            ledger['N2611']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadVec2Vec2Proof',
            ledger['N2611']['runtime_proof'],
        )
        for name in [
            'test_c08_type_io_read_vec2_vec2_registration',
            'test_all_c08_type_io_read_vec2_vec2_input_evidence_is_exact',
            'test_type_io_read_vec2_vec2_state',
            'test_reference_graph_and_actual_c08_type_io_read_vec2_vec2',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2611']['tests'])
        for symbol_name in [
            'source_type_io_read_vec2_vec2_state_input.base_x',
            'source_type_io_read_vec2_vec2_state_input.base_y',
            'source_type_io_read_vec2_vec2_state_input.fx',
            'source_type_io_read_vec2_vec2_state_input.fy',
            'source_type_io_read_vec2_vec2_state_result.x',
            'source_type_io_read_vec2_vec2_state_result.y',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_vec2_vec2_state'))
        self.assertTrue(ledger['N2611']['deferred_exprs'])

    def test_all_c08_type_io_read_vec2_vec2_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_type_io_read_vec2_vec2_state_input.base_x',
            'source_type_io_read_vec2_vec2_state_input.base_y',
            'source_type_io_read_vec2_vec2_state_input.fx',
            'source_type_io_read_vec2_vec2_state_input.fy',
            'source_type_io_read_vec2_vec2_state_result.x',
            'source_type_io_read_vec2_vec2_state_result.y',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_vec2_vec2_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2611']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_vec2_vec2_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readVec2(Reads, Vec2) (TypeIO.java:909-910):
        # the GD function follows the frame of the
        # C8-27 SLOT-A1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (909 -> 1221).
        self.assertIn('static func source_type_io_read_vec2_vec2_state(base_x: float, base_y: float, fx: float, fy: float) -> Dictionary:', type_io_state)
        self.assertIn('return {"x": fx, "y": fy}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_vec2_vec2_state'), type_io_state.index('static func source_type_io_read_vec2_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_vec2_vec2(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadVec2Vec2Proof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_VEC_2_VEC_2_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
