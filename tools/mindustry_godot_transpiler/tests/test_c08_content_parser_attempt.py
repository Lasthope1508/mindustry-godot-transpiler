import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserAttemptProof.gd'

PROOF_KEYS = ['clean_run', 'clean_not_marked', 'throw_marks', 'throw_dispatch_err', 'already_errored_not_overwritten', 'no_minfo_no_mark', 'null_content_rethrows', 'content_not_mutated']
EXPECTED_EXPRS = ['    private void attempt(Runnable run){', '            run.run();', "            //don't overwrite double errors", '            markError(currentContent, t);']
SYMBOLS = ['source_content_parser_attempt_state_input.current_content', 'source_content_parser_attempt_state_input.run_throws', 'source_content_parser_attempt_state_input.error', 'source_content_parser_attempt_state_result.ran', 'source_content_parser_attempt_state_result.throws', 'source_content_parser_attempt_state_result.marked', 'source_content_parser_attempt_state_result.dispatch', 'source_content_parser_attempt_state_result.log_message', 'source_content_parser_attempt_state_result.minfo', 'source_content_parser_attempt_state_result.errored_content']


class C08ContentParserAttemptTests(unittest.TestCase):
    def test_c08_content_parser_attempt_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.attempt(Runnable)', ledger['N2745']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2745']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_attempt_state', ledger['N2745']['godot_owner'])
        self.assertIn('/root/C08ContentParserAttemptProof', ledger['N2745']['runtime_proof'])
        for name in ['test_c08_content_parser_attempt_registration', 'test_all_c08_content_parser_attempt_input_evidence_is_exact', 'test_content_parser_attempt_state', 'test_reference_graph_and_actual_c08_content_parser_attempt']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2745']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentParserState.source_content_parser_attempt_state'))
        self.assertTrue(ledger['N2745']['deferred_exprs'])

    def test_all_c08_content_parser_attempt_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_attempt_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2745']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_attempt_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_content_parser_attempt_state(', state)
        self.assertLess(state.index('static func source_content_parser_parser_state('), state.index('static func source_content_parser_attempt_state('))
        self.assertLess(state.index('static func source_content_parser_attempt_state('), state.index('static func source_content_parser_finish_parsing_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_attempt(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserAttemptProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_ATTEMPT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
