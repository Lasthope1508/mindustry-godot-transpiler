import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadObjectBoxedProof.gd'

PROOF_KEYS = ['result_returned', 'op_shape', 'mapper_null', 'completed', 'box_true', 'box_false', 'null_result_kept', 'single_op']

EXPECTED_EXPRS = ['    public static @Nullable Object readObjectBoxed(Reads read, boolean box){', '        return readObject(read, box, null);']

INPUT_SYMBOLS = ['source_type_io_read_object_boxed_state_input.read_stream', 'source_type_io_read_object_boxed_state_input.box', 'source_type_io_read_object_boxed_state_input.result', 'source_type_io_read_object_boxed_state_result.ops', 'source_type_io_read_object_boxed_state_result.result', 'source_type_io_read_object_boxed_state_result.completed']


class C08TypeIOReadObjectBoxedTests(unittest.TestCase):
    def test_c08_type_io_read_object_boxed_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.readObjectBoxed(Reads,boolean)', ledger['N2863']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2863']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_read_object_boxed_state', ledger['N2863']['godot_owner'])
        self.assertIn('/root/C08TypeIOReadObjectBoxedProof', ledger['N2863']['runtime_proof'])
        for name in ['test_c08_type_io_read_object_boxed_registration', 'test_all_c08_type_io_read_object_boxed_input_evidence_is_exact', 'test_type_io_read_object_boxed_state', 'test_reference_graph_and_actual_c08_type_io_read_object_boxed']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2863']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_object_boxed_state'))
        self.assertTrue(ledger['N2863']['deferred_exprs'])

    def test_all_c08_type_io_read_object_boxed_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_object_boxed_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2863']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_object_boxed_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_read_object_state('), state_text.index('static func source_type_io_read_object_boxed_state('))
        self.assertLess(state_text.index('static func source_type_io_read_object_boxed_state('), state_text.index('static func source_type_io_read_object_mapper_state('))
        self.assertIn('static func source_type_io_read_object_boxed_state(read_stream: Variant, box: bool, result: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_object_boxed(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadObjectBoxedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_OBJECT_BOXED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
