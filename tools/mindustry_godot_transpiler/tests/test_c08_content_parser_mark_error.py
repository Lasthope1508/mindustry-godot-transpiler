import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserMarkErrorProof.gd'

PROOF_KEYS = ['content_parser_mark_error_marked', 'content_parser_mark_error_log_message', 'content_parser_mark_error_minfo_fields', 'content_parser_mark_error_error_text', 'content_parser_mark_error_base_error', 'content_parser_mark_error_errored_append', 'content_parser_mark_error_null_mod', 'content_parser_mark_error_input_untouched']

EXPECTED_EXPRS = ['    public void markError(Content content, LoadedMod mod, Fi file, Throwable error){', '        Log.err("Error loading content: " + file, error);', '        content.minfo.mod = mod;', '        content.minfo.sourceFile = file;', '        content.minfo.error = makeError(error, file);', '        content.minfo.baseError = error;', '        if(mod != null){', '            mod.erroredContent.add(content);']

INPUT_SYMBOLS = ['source_content_parser_mark_error_input.content', 'source_content_parser_mark_error_input.mod', 'source_content_parser_mark_error_input.file', 'source_content_parser_mark_error_input.error', 'source_content_parser_mark_error_result.marked', 'source_content_parser_mark_error_result.dispatch', 'source_content_parser_mark_error_result.log_message', 'source_content_parser_mark_error_result.minfo', 'source_content_parser_mark_error_result.errored_content']


class C08ContentParserMarkErrorTests(unittest.TestCase):
    def test_c08_content_parser_mark_error_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.markError(Content, LoadedMod, Fi, Throwable)', ledger['N2708']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2708']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_mark_error_state', ledger['N2708']['godot_owner'])
        self.assertIn('/root/C08ContentParserMarkErrorProof', ledger['N2708']['runtime_proof'])
        for name in ['test_c08_content_parser_mark_error_registration', 'test_all_c08_content_parser_mark_error_input_evidence_is_exact', 'test_content_parser_mark_error_state', 'test_reference_graph_and_actual_c08_content_parser_mark_error']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2708']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_mark_error_state'))
        self.assertTrue(ledger['N2708']['deferred_exprs'])

    def test_all_c08_content_parser_mark_error_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_mark_error_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2708']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_mark_error_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_parser_state('), state_text.index('static func source_content_parser_mark_error_state('))
        self.assertIn('static func source_content_parser_mark_error_state(content: Dictionary, mod: Variant, file: Dictionary, error: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_mark_error(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserMarkErrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_MARK_ERROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
