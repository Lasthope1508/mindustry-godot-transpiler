import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserReadValueProof.gd'

PROOF_KEYS = ['read_value_full_ops', 'read_value_null_t_skips', 'read_value_wrapper_skips', 'read_value_primitive_skips', 'read_value_null_type_runs', 'read_value_non_object_no_listeners', 'read_value_short_circuit_flags', 'read_value_result_identity']

EXPECTED_EXPRS = ['        public <T> T readValue(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', '            T t = internalRead(type, elementType, jsonData, keyType);', '            if(t != null && !Reflect.isWrapper(t.getClass()) && (type == null || !type.isPrimitive())){', '                checkNullFields(t);', '                if(jsonData.isObject()){', '                    listeners.each(hook -> hook.parsed(type, jsonData, t));', '                }', '            }', '            return t;', '        }']

INPUT_SYMBOLS = ['source_content_parser_read_value_state_input.type_name', 'source_content_parser_read_value_state_input.element_type_name', 'source_content_parser_read_value_state_input.key_type_name', 'source_content_parser_read_value_state_input.t', 'source_content_parser_read_value_state_input.t_is_wrapper', 'source_content_parser_read_value_state_input.type_is_primitive', 'source_content_parser_read_value_state_input.json_is_object', 'source_content_parser_read_value_state_result.result', 'source_content_parser_read_value_state_result.check_null_fields', 'source_content_parser_read_value_state_result.listeners_parsed', 'source_content_parser_read_value_state_result.wrapper_checked', 'source_content_parser_read_value_state_result.primitive_checked', 'source_content_parser_read_value_state_result.object_checked', 'source_content_parser_read_value_state_result.ops']


class C08ContentParserReadValueTests(unittest.TestCase):
    def test_c08_content_parser_read_value_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.readValue(Class<T>,Class,JsonValue,Class)', ledger['N2822']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2822']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_read_value_state', ledger['N2822']['godot_owner'])
        self.assertIn('/root/C08ContentParserReadValueProof', ledger['N2822']['runtime_proof'])
        for name in ['test_c08_content_parser_read_value_registration', 'test_all_c08_content_parser_read_value_input_evidence_is_exact', 'test_content_parser_read_value_state', 'test_reference_graph_and_actual_c08_content_parser_read_value']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2822']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_value_state'))
        self.assertTrue(ledger['N2822']['deferred_exprs'])

    def test_all_c08_content_parser_read_value_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_value_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2822']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_read_value_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_new_instance_state('), state_text.index('static func source_content_parser_read_value_state('))
        self.assertLess(state_text.index('static func source_content_parser_read_value_state('), state_text.index('static func source_content_parser_read_block_consumers_state('))
        self.assertIn('static func source_content_parser_read_value_state(type_name: Variant, element_type_name: Variant, key_type_name: Variant, t: Variant, t_is_wrapper: bool, type_is_primitive: bool, json_is_object: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_read_value(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserReadValueProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_READ_VALUE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
