import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserCheckNullFieldsProof.gd'

PROOF_KEYS = ['check_null_fields_null_guard', 'check_null_fields_arc_guard', 'check_null_fields_primitive_skip', 'check_null_fields_nullable_skip', 'check_null_fields_implicit_nullable', 'check_null_fields_missing_throws', 'check_null_fields_anonymous_super', 'check_null_fields_get_throws_wrapped']

EXPECTED_EXPRS = ['public class ContentParser{', '    void checkNullFields(Object object){', '        if(object == null || object instanceof Number || object instanceof String || toBeParsed.contains(object) || object.getClass().getName().startsWith("arc.")) return;', '        parser.getFields(object.getClass()).values().toSeq().each(field -> {', '            try{', '                if(field.field.getType().isPrimitive()) return;', '                if(!field.field.isAnnotationPresent(Nullable.class) && field.field.get(object) == null && !implicitNullable.contains(field.field.getType())){', '                    throw new RuntimeException("\'" + field.field.getName() + "\' in " +', '                        ((object.getClass().isAnonymousClass() ? object.getClass().getSuperclass() : object.getClass()).getSimpleName()) +', '                        " is missing! " + object + "." + field.field.getName() + " cannot be null.");', '                }', '            }catch(Exception e){', '                throw new RuntimeException(e);', '            }', '        });', '    }']

INPUT_SYMBOLS = ['source_content_parser_check_null_fields_state_input.object', 'source_content_parser_check_null_fields_state_result.throws', 'source_content_parser_check_null_fields_state_result.error_message', 'source_content_parser_check_null_fields_state_result.checked', 'source_content_parser_check_null_fields_state_result.ops']


class C08ContentParserCheckNullFieldsTests(unittest.TestCase):
    def test_c08_content_parser_check_null_fields_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.checkNullFields(Object)', ledger['N2807']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2807']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_check_null_fields_state', ledger['N2807']['godot_owner'])
        self.assertIn('/root/C08ContentParserCheckNullFieldsProof', ledger['N2807']['runtime_proof'])
        for name in ['test_c08_content_parser_check_null_fields_registration', 'test_all_c08_content_parser_check_null_fields_input_evidence_is_exact', 'test_content_parser_check_null_fields_state', 'test_reference_graph_and_actual_c08_content_parser_check_null_fields']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2807']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_check_null_fields_state'))
        self.assertTrue(ledger['N2807']['deferred_exprs'])

    def test_all_c08_content_parser_check_null_fields_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_check_null_fields_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2807']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_check_null_fields_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_field_opt_state('), state_text.index('static func source_content_parser_check_null_fields_state('))
        self.assertLess(state_text.index('static func source_content_parser_check_null_fields_state('), state_text.index('static func source_content_parser_read_fields_strip_state('))
        self.assertIn('static func source_content_parser_check_null_fields_state(object: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_check_null_fields(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserCheckNullFieldsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_CHECK_NULL_FIELDS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
