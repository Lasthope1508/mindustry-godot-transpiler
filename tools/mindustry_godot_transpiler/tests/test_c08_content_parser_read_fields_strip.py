import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserReadFieldsStripProof.gd'

PROOF_KEYS = ['read_fields_strip_removes_type', 'read_fields_strip_keeps_others', 'read_fields_strip_no_strip', 'read_fields_strip_missing_type', 'read_fields_strip_ops_order', 'read_fields_strip_result_identity', 'read_fields_strip_object_identity', 'read_fields_strip_input_untouched']

EXPECTED_EXPRS = ['public class ContentParser{', '    private void readFields(Object object, JsonValue jsonMap, boolean stripType){', '        if(stripType) jsonMap.remove("type");', '        readFields(object, jsonMap);', '    }']

INPUT_SYMBOLS = ['source_content_parser_read_fields_strip_state_input.object', 'source_content_parser_read_fields_strip_state_input.json_map', 'source_content_parser_read_fields_strip_state_input.strip_type', 'source_content_parser_read_fields_strip_state_input.result', 'source_content_parser_read_fields_strip_state_result.result', 'source_content_parser_read_fields_strip_state_result.keys', 'source_content_parser_read_fields_strip_state_result.ops']


class C08ContentParserReadFieldsStripTests(unittest.TestCase):
    def test_c08_content_parser_read_fields_strip_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.readFields(Object, JsonValue, boolean)', ledger['N2807']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2807']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_read_fields_strip_state', ledger['N2807']['godot_owner'])
        self.assertIn('/root/C08ContentParserReadFieldsStripProof', ledger['N2807']['runtime_proof'])
        for name in ['test_c08_content_parser_read_fields_strip_registration', 'test_all_c08_content_parser_read_fields_strip_input_evidence_is_exact', 'test_content_parser_read_fields_strip_state', 'test_reference_graph_and_actual_c08_content_parser_read_fields_strip']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2807']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_fields_strip_state'))
        self.assertTrue(ledger['N2807']['deferred_exprs'])

    def test_all_c08_content_parser_read_fields_strip_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_fields_strip_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2807']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_read_fields_strip_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_check_null_fields_state('), state_text.index('static func source_content_parser_read_fields_strip_state('))
        self.assertLess(state_text.index('static func source_content_parser_read_fields_strip_state('), state_text.index('static func source_content_parser_resolve_def_state('))
        self.assertIn('static func source_content_parser_read_fields_strip_state(object: Variant, json_map: Dictionary, strip_type: bool, result: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_read_fields_strip(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserReadFieldsStripProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_READ_FIELDS_STRIP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
