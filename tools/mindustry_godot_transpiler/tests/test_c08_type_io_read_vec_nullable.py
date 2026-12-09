import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadVecNullableProof.gd'

PROOF_KEYS = ['vec_nullable_value_is_dict', 'vec_nullable_nan_x_is_null', 'vec_nullable_nan_y_is_null', 'vec_nullable_nan_both_is_null', 'vec_nullable_returns_null_or_dict', 'vec_nullable_deterministic', 'vec_nullable_stateless_across_calls', 'vec_nullable_zero_is_dict']

EXPECTED_EXPRS = ['    public static @Nullable Vec2 readVecNullable(Reads read){', '        float x = read.f(), y = read.f();', '        return Float.isNaN(x) || Float.isNaN(y) ? null : new Vec2(x, y);', 'public class TypeIO{']


class C08TypeIoReadVecNullableTests(unittest.TestCase):
    def test_c08_type_io_read_vec_nullable_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readVecNullable(Reads) (TypeIO.java:894-897)
        # is one of the six bundled TypeIO composite
        # decodes of N2653 (batch C8-35 SLOT-B2, Tier B).
        # Frame: the GD function receives the two already-
        # read floats and returns {"vec": null} when
        # either is NaN, else {"vec": {"x", "y"}} -- the
        # same dict shape readVec2 returns, carried under
        # the "vec" key (the readContent precedent).
        # (Draft says "Vec3 + flag byte"; the pinned
        # upstream body is a Vec2 with a NaN sentinel
        # on two floats -- the Java wins.)
        self.assertIn(
            'TypeIO.readVecNullable(Reads)',
            ledger['N2653']['java_method'],
        )
        for symbol_name in ['source_type_io_read_vec_nullable_state_input.fx', 'source_type_io_read_vec_nullable_state_input.fy', 'source_type_io_read_vec_nullable_state_result.vec']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2653']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_vec_nullable_state',
            ledger['N2653']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadVecNullableProof',
            ledger['N2653']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_vec_nullable_registration', 'test_all_c08_type_io_read_vec_nullable_input_evidence_is_exact', 'test_type_io_read_vec_nullable_state', 'test_reference_graph_and_actual_c08_type_io_read_vec_nullable']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2653']['tests'])
        for symbol_name in ['source_type_io_read_vec_nullable_state_input.fx', 'source_type_io_read_vec_nullable_state_input.fy', 'source_type_io_read_vec_nullable_state_result.vec']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_vec_nullable_state'))
        self.assertTrue(ledger['N2653']['deferred_exprs'])

    def test_all_c08_type_io_read_vec_nullable_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_vec_nullable_state_input.fx', 'source_type_io_read_vec_nullable_state_input.fy', 'source_type_io_read_vec_nullable_state_result.vec']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_vec_nullable_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2653']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_vec_nullable_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readVecNullable(Reads) (TypeIO.java:894-897):
        # the GD function follows the frame of the
        # C8-30 SLOT-B2 draft (corrected: Vec2, not
        # Vec3 -- two floats, NaN sentinel). The
        # return is the Dictionary envelope {"vec":
        # null} when either float is NaN, else
        # {"vec": {"x", "y"}}. Function order in
        # the GD file follows the Java order (837
        # readMarkerControl -> 894 readVecNullable
        # -> 909 readVec2).
        self.assertIn('static func source_type_io_read_vec_nullable_state(fx: float, fy: float) -> Dictionary:', type_io_state)
        self.assertIn('return {"vec": null if is_nan(fx) or is_nan(fy) else {"x": fx, "y": fy}}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_marker_control_state'), type_io_state.index('static func source_type_io_read_vec_nullable_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_vec_nullable_state'), type_io_state.index('static func source_type_io_read_vec2_vec2_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_vec_nullable(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadVecNullableProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_VEC_NULLABLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
