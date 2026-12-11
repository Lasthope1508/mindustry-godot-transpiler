import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserGetStringProof.gd'

PROOF_KEYS = ['content_parser_get_string_present', 'content_parser_get_string_missing_throws', 'content_parser_get_string_null_child', 'content_parser_get_string_present_no_error', 'content_parser_get_string_empty_missing', 'content_parser_get_string_key_in_message', 'content_parser_get_string_other_keys_ignored', 'content_parser_get_string_input_untouched']

EXPECTED_EXPRS = ['    private String getString(JsonValue value, String key){', '        if(value.has(key)){', '            return value.getString(key);', '            throw new IllegalArgumentException("You are missing a \\"" + key + "\\". It must be added before the file can be parsed.");']

INPUT_SYMBOLS = ['source_content_parser_get_string_input.value', 'source_content_parser_get_string_input.key', 'source_content_parser_get_string_result.value', 'source_content_parser_get_string_result.error']


class C08ContentParserGetStringTests(unittest.TestCase):
    def test_c08_content_parser_get_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.getString(JsonValue, String)', ledger['N2708']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2708']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_get_string_state', ledger['N2708']['godot_owner'])
        self.assertIn('/root/C08ContentParserGetStringProof', ledger['N2708']['runtime_proof'])
        for name in ['test_c08_content_parser_get_string_registration', 'test_all_c08_content_parser_get_string_input_evidence_is_exact', 'test_content_parser_get_string_state', 'test_reference_graph_and_actual_c08_content_parser_get_string']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2708']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_get_string_state'))
        self.assertTrue(ledger['N2708']['deferred_exprs'])

    def test_all_c08_content_parser_get_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_get_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2708']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_get_string_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_get_string_state('), state_text.index('static func source_content_parser_get_type_state('))
        self.assertIn('static func source_content_parser_get_string_state(value: Dictionary, key: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_get_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserGetStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_GET_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
