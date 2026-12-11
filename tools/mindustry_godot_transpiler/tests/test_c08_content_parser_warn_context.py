import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserWarnContextProof.gd'

PROOF_KEYS = ['dispatch_warn', 'string_kept', 'format_kept', 'context_ignored', 'null_context_ok', 'three_keys', 'empty_format_kept', 'dispatch_is_string']

EXPECTED_EXPRS = ['public class ContentParser{', '    void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String string, Object... format){', '        Log.warn(string, format);']

INPUT_SYMBOLS = ['source_content_parser_warn_context_input.current_content', 'source_content_parser_warn_context_input.current_file', 'source_content_parser_warn_context_input.string', 'source_content_parser_warn_context_input.format', 'source_content_parser_warn_context_result.dispatch', 'source_content_parser_warn_context_result.string', 'source_content_parser_warn_context_result.format']


class C08ContentParserWarnContextTests(unittest.TestCase):
    def test_c08_content_parser_warn_context_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.warnContext(Content, Fi, String, Object...)', ledger['N2698']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2698']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_warn_context_state', ledger['N2698']['godot_owner'])
        self.assertIn('/root/C08ContentParserWarnContextProof', ledger['N2698']['runtime_proof'])
        for name in ['test_c08_content_parser_warn_context_registration', 'test_all_c08_content_parser_warn_context_input_evidence_is_exact', 'test_content_parser_warn_context_state', 'test_reference_graph_and_actual_c08_content_parser_warn_context']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2698']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_warn_context_state'))
        self.assertTrue(ledger['N2698']['deferred_exprs'])

    def test_all_c08_content_parser_warn_context_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_warn_context_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2698']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_warn_context_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_content_parser_warn_context_state(current_content: Variant, current_file: Variant, string: String, format: Array) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_content_parser_warn_state'), state_text.index('static func source_content_parser_warn_context_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_warn_context(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserWarnContextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_WARN_CONTEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
