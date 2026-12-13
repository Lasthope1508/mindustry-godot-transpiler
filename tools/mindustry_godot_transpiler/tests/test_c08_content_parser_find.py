import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserFindProof.gd'

PROOF_KEYS = ['vanilla_found', 'vanilla_identity', 'fallback_found', 'fallback_queried', 'miss_throws_exact', 'miss_no_mod_single_query', 'vanilla_wins_over_fallback', 'lookup_not_mutated']
EXPECTED_EXPRS = ['    private <T extends Content> T find(ContentType type, String name){', '        Content c = Vars.content.getByName(type, name);', '        if(c == null && currentMod != null) c = Vars.content.getByName(type, currentMod.name + "-" + name);', '        if(c == null) throw new IllegalArgumentException("No " + type + " found with name \'" + name + "\'");', '        return (T)c;']
SYMBOLS = ['source_content_parser_find_state_input.type_name', 'source_content_parser_find_state_input.name', 'source_content_parser_find_state_input.current_mod_name', 'source_content_parser_find_state_input.lookup', 'source_content_parser_find_state_result.content', 'source_content_parser_find_state_result.error', 'source_content_parser_find_state_result.queried_names']


class C08ContentParserFindTests(unittest.TestCase):
    def test_c08_content_parser_find_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.find(ContentType, String)', ledger['N2745']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2745']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_find_state', ledger['N2745']['godot_owner'])
        self.assertIn('/root/C08ContentParserFindProof', ledger['N2745']['runtime_proof'])
        for name in ['test_c08_content_parser_find_registration', 'test_all_c08_content_parser_find_input_evidence_is_exact', 'test_content_parser_find_state', 'test_reference_graph_and_actual_c08_content_parser_find']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2745']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentParserState.source_content_parser_find_state'))
        self.assertTrue(ledger['N2745']['deferred_exprs'])

    def test_all_c08_content_parser_find_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_find_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2745']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_find_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_content_parser_find_state(', state)
        self.assertLess(state.index('static func source_content_parser_get_type_state('), state.index('static func source_content_parser_find_state('))
        self.assertLess(state.index('static func source_content_parser_find_state('), state.index('static func source_content_parser_parser_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_find(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserFindProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_FIND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
