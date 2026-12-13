import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserFieldProof.gd'

PROOF_KEYS = ['field_value_identity', 'field_not_throws', 'field_ops_order', 'field_null_value_throws', 'field_null_message_exact', 'field_missing_throws', 'field_missing_message_passthrough', 'field_missing_ops_truncated']

EXPECTED_EXPRS = ['public class ContentParser{', '    /** Gets a field from a static class by name, throwing a descriptive exception if not found. */', '    private Object field(Class<?> type, String name){', '        try{', '            Object b = type.getField(name).get(null);', '            if(b == null) throw new IllegalArgumentException(type.getSimpleName() + ": not found: \'" + name + "\'");', '            return b;', '        }catch(Exception e){', '            throw new RuntimeException(e);', '        }', '    }']

INPUT_SYMBOLS = ['source_content_parser_field_state_input.type_name', 'source_content_parser_field_state_input.simple_name', 'source_content_parser_field_state_input.name', 'source_content_parser_field_state_input.field_found', 'source_content_parser_field_state_input.field_value', 'source_content_parser_field_state_input.error_message', 'source_content_parser_field_state_result.value', 'source_content_parser_field_state_result.throws', 'source_content_parser_field_state_result.error_message', 'source_content_parser_field_state_result.ops']


class C08ContentParserFieldTests(unittest.TestCase):
    def test_c08_content_parser_field_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.field(Class<?>, String)', ledger['N2759']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2759']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_field_state', ledger['N2759']['godot_owner'])
        self.assertIn('/root/C08ContentParserFieldProof', ledger['N2759']['runtime_proof'])
        for name in ['test_c08_content_parser_field_registration', 'test_all_c08_content_parser_field_input_evidence_is_exact', 'test_content_parser_field_state', 'test_reference_graph_and_actual_c08_content_parser_field']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2759']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_field_state'))
        self.assertTrue(ledger['N2759']['deferred_exprs'])

    def test_all_c08_content_parser_field_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_field_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2759']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_field_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_field_state('), state_text.index('static func source_content_parser_field_opt_state('))
        self.assertIn('static func source_content_parser_field_state(type_name: String, simple_name: String, name: String, field_found: bool, field_value: Variant, error_message: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_field(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserFieldProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_FIELD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
