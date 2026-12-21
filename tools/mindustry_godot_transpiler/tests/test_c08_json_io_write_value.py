import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOWriteValueProof.gd'

PROOF_KEYS = ['mappable_name_written', 'op_shape', 'completed', 'super_leg_ops', 'super_called_flag', 'null_value_super', 'writer_throw_wrapped', 'throw_no_super']

EXPECTED_EXPRS = ['        public void writeValue(Object value, Class knownType, Class elementType){', '            if(value instanceof MappableContent c){', '                    getWriter().value(c.name);', '                }catch(IOException e){', '                    throw new RuntimeException(e);', '                super.writeValue(value, knownType, elementType);']

INPUT_SYMBOLS = ['source_json_io_write_value_state_input.value_is_mappable', 'source_json_io_write_value_state_input.value_name', 'source_json_io_write_value_state_input.value', 'source_json_io_write_value_state_input.known_type', 'source_json_io_write_value_state_input.element_type', 'source_json_io_write_value_state_input.writer_throws', 'source_json_io_write_value_state_result.ops', 'source_json_io_write_value_state_result.written', 'source_json_io_write_value_state_result.error', 'source_json_io_write_value_state_result.completed', 'source_json_io_write_value_state_result.super_called']


class C08JsonIoWriteValueTests(unittest.TestCase):
    def test_c08_json_io_write_value_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.writeValue(Object,Class,Class)', ledger['N2868']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2868']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_write_value_state', ledger['N2868']['godot_owner'])
        self.assertIn('/root/C08JsonIOWriteValueProof', ledger['N2868']['runtime_proof'])
        for name in ['test_c08_json_io_write_value_registration', 'test_all_c08_json_io_write_value_input_evidence_is_exact', 'test_json_io_write_value_state', 'test_reference_graph_and_actual_c08_json_io_write_value']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2868']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_write_value_state'))
        self.assertTrue(ledger['N2868']['deferred_exprs'])

    def test_all_c08_json_io_write_value_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_write_value_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2868']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_write_value_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_write_value_state('), state_text.index('static func source_json_io_convert_to_string_state('))
        self.assertIn('static func source_json_io_write_value_state(value_is_mappable: bool, value_name: Variant, value: Variant, known_type: Variant, element_type: Variant, writer_throws: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_write_value(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOWriteValueProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_WRITE_VALUE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
