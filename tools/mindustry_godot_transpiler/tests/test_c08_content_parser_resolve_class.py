import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserResolveClassProof.gd'

PROOF_KEYS = ['resolve_class_allowed_super', 'resolve_class_disallowed_throws', 'resolve_class_error_message_exact', 'resolve_class_disallowed_no_super_op', 'resolve_class_allowed_ops', 'resolve_class_super_identity', 'resolve_class_empty_name_message', 'resolve_class_throws_flag']

EXPECTED_EXPRS = ['public class ContentParser{', '    private Json parser = new Json(){', '        protected <T> Class<T> resolveClass(String className){', '            if(allowClassResolution){', '                return super.resolveClass(className);', '            }else{', '                throw new SerializationException("Resolving arbitrary classes (" + className + ") is not allowed. Use short names for classes only (without the package prefix).");', '            }', '        }']

INPUT_SYMBOLS = ['source_content_parser_resolve_class_state_input.allow_class_resolution', 'source_content_parser_resolve_class_state_input.class_name', 'source_content_parser_resolve_class_state_input.super_resolved', 'source_content_parser_resolve_class_state_result.resolved', 'source_content_parser_resolve_class_state_result.throws', 'source_content_parser_resolve_class_state_result.error_message', 'source_content_parser_resolve_class_state_result.ops']


class C08ContentParserResolveClassTests(unittest.TestCase):
    def test_c08_content_parser_resolve_class_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.resolveClass(String)', ledger['N2822']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2822']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_resolve_class_state', ledger['N2822']['godot_owner'])
        self.assertIn('/root/C08ContentParserResolveClassProof', ledger['N2822']['runtime_proof'])
        for name in ['test_c08_content_parser_resolve_class_registration', 'test_all_c08_content_parser_resolve_class_input_evidence_is_exact', 'test_content_parser_resolve_class_state', 'test_reference_graph_and_actual_c08_content_parser_resolve_class']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2822']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_resolve_class_state'))
        self.assertTrue(ledger['N2822']['deferred_exprs'])

    def test_all_c08_content_parser_resolve_class_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_resolve_class_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2822']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_resolve_class_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_resolve_class_state('), state_text.index('static func source_content_parser_new_instance_state('))
        self.assertIn('static func source_content_parser_resolve_class_state(allow_class_resolution: bool, name: String, super_resolved: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_resolve_class(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserResolveClassProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_RESOLVE_CLASS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
