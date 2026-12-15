import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserMakeClassProof.gd'

PROOF_KEYS = ['make_class_instance_identity', 'make_class_ops_order', 'make_class_no_arg_constructor', 'make_class_set_accessible', 'make_class_missing_constructor_throws', 'make_class_missing_ops_truncated', 'make_class_instance_throws_wrapped', 'make_class_instance_throws_ops_complete']

EXPECTED_EXPRS = ['public class ContentParser{', '    <T> T make(Class<T> type){', '        try{', '            Constructor<T> cons = type.getDeclaredConstructor();', '            cons.setAccessible(true);', '            return cons.newInstance();', '        }catch(Exception e){', '            throw new RuntimeException(e);', '        }', '    }']

INPUT_SYMBOLS = ['source_content_parser_make_class_state_input.type_name', 'source_content_parser_make_class_state_input.constructor_found', 'source_content_parser_make_class_state_input.instance', 'source_content_parser_make_class_state_input.instance_throws', 'source_content_parser_make_class_state_result.instance', 'source_content_parser_make_class_state_result.throws', 'source_content_parser_make_class_state_result.ops']


class C08ContentParserMakeClassTests(unittest.TestCase):
    def test_c08_content_parser_make_class_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.make(Class<T>)', ledger['N2788']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2788']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_make_class_state', ledger['N2788']['godot_owner'])
        self.assertIn('/root/C08ContentParserMakeClassProof', ledger['N2788']['runtime_proof'])
        for name in ['test_c08_content_parser_make_class_registration', 'test_all_c08_content_parser_make_class_input_evidence_is_exact', 'test_content_parser_make_class_state', 'test_reference_graph_and_actual_c08_content_parser_make_class']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2788']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_make_class_state'))
        self.assertTrue(ledger['N2788']['deferred_exprs'])

    def test_all_c08_content_parser_make_class_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_make_class_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2788']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_make_class_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_parse_meshes_state('), state_text.index('static func source_content_parser_make_class_state('))
        self.assertLess(state_text.index('static func source_content_parser_make_class_state('), state_text.index('static func source_content_parser_make_state('))
        self.assertIn('static func source_content_parser_make_class_state(type_name: String, constructor_found: bool, instance: Variant, instance_throws: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_make_class(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserMakeClassProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_MAKE_CLASS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
