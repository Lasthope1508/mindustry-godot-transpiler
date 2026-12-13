import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserFinishParsingProof.gd'

PROOF_KEYS = ['attempt_order', 'marked_only_throwers', 'queues_cleared', 'current_nulled', 'ops_order', 'empty_queues', 'throw_does_not_stop_queue', 'inputs_not_mutated']
EXPECTED_EXPRS = ['    public void finishParsing(){', '        reads.each(this::attempt);', '        postreads.each(this::attempt);', '        reads.clear();', '        postreads.clear();', '        toBeParsed.clear();', '        currentMod = null;', '        currentFile = null;']
SYMBOLS = ['source_content_parser_finish_parsing_state_input.reads', 'source_content_parser_finish_parsing_state_input.postreads', 'source_content_parser_finish_parsing_state_result.attempted', 'source_content_parser_finish_parsing_state_result.marked', 'source_content_parser_finish_parsing_state_result.reads', 'source_content_parser_finish_parsing_state_result.postreads', 'source_content_parser_finish_parsing_state_result.to_be_parsed', 'source_content_parser_finish_parsing_state_result.current_mod', 'source_content_parser_finish_parsing_state_result.current_file', 'source_content_parser_finish_parsing_state_result.ops']


class C08ContentParserFinishParsingTests(unittest.TestCase):
    def test_c08_content_parser_finish_parsing_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.finishParsing()', ledger['N2745']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2745']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_finish_parsing_state', ledger['N2745']['godot_owner'])
        self.assertIn('/root/C08ContentParserFinishParsingProof', ledger['N2745']['runtime_proof'])
        for name in ['test_c08_content_parser_finish_parsing_registration', 'test_all_c08_content_parser_finish_parsing_input_evidence_is_exact', 'test_content_parser_finish_parsing_state', 'test_reference_graph_and_actual_c08_content_parser_finish_parsing']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2745']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentParserState.source_content_parser_finish_parsing_state'))
        self.assertTrue(ledger['N2745']['deferred_exprs'])

    def test_all_c08_content_parser_finish_parsing_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_finish_parsing_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2745']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_finish_parsing_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_content_parser_finish_parsing_state(', state)
        self.assertLess(state.index('static func source_content_parser_attempt_state('), state.index('static func source_content_parser_finish_parsing_state('))
        self.assertLess(state.index('static func source_content_parser_finish_parsing_state('), state.index('static func source_content_parser_check_init_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_finish_parsing(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserFinishParsingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_FINISH_PARSING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
