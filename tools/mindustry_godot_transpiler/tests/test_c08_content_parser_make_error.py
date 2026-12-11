import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserMakeErrorProof.gd'

PROOF_KEYS = ['content_parser_make_error_causes_format', 'content_parser_make_error_json_parse_branch', 'content_parser_make_error_json_parse_null_message_falls_through', 'content_parser_make_error_npe_neat', 'content_parser_make_error_strips_prefixes', 'content_parser_make_error_exception_stripped_all', 'content_parser_make_error_null_cause_message', 'content_parser_make_error_multiple_causes_order']

EXPECTED_EXPRS = ['    private String makeError(Throwable t, Fi file){', '        StringBuilder builder = new StringBuilder();', '        builder.append("[lightgray]").append("File: ").append(file.name()).append("[]\\n\\n");', '        if(t.getMessage() != null && t instanceof JsonParseException){', '            builder.append("[accent][[JsonParse][] ").append(":\\n").append(t.getMessage());', '        }else if(t instanceof NullPointerException){', '            builder.append(Strings.neatError(t));', '            Seq<Throwable> causes = Strings.getCauses(t);', '                builder.append("[accent][[").append(e.getClass().getSimpleName().replace("Exception", ""))', '                e.getMessage().replace("mindustry.", "").replace("arc.", "") : "").append("\\n");', '        return builder.toString();']

INPUT_SYMBOLS = ['source_content_parser_make_error_input.error', 'source_content_parser_make_error_input.file_name', 'source_content_parser_make_error_result.error_text']


class C08ContentParserMakeErrorTests(unittest.TestCase):
    def test_c08_content_parser_make_error_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.makeError(Throwable, Fi)', ledger['N2708']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2708']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_make_error_state', ledger['N2708']['godot_owner'])
        self.assertIn('/root/C08ContentParserMakeErrorProof', ledger['N2708']['runtime_proof'])
        for name in ['test_c08_content_parser_make_error_registration', 'test_all_c08_content_parser_make_error_input_evidence_is_exact', 'test_content_parser_make_error_state', 'test_reference_graph_and_actual_c08_content_parser_make_error']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2708']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_make_error_state'))
        self.assertTrue(ledger['N2708']['deferred_exprs'])

    def test_all_c08_content_parser_make_error_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_make_error_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2708']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_make_error_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_mark_error_content_state('), state_text.index('static func source_content_parser_make_error_state('))
        self.assertIn('static func source_content_parser_make_error_state(error: Dictionary, file_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_make_error(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserMakeErrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_MAKE_ERROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
