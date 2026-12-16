import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserParseProgressOpProof.gd'

PROOF_KEYS = ['parse_progress_op_inv', 'parse_progress_op_delay', 'parse_progress_op_sustain_defaults', 'parse_progress_op_add_amount', 'parse_progress_op_add_other', 'parse_progress_op_sin_offset_default', 'parse_progress_op_curve_interp', 'parse_progress_op_unknown_throws']

EXPECTED_EXPRS = ['public class ContentParser{', '    private PartProgress parseProgressOp(PartProgress base, String op, JsonValue data){', '        //I have to hard-code this, no easy way of getting parameter names, unfortunately', '        return switch(op){', '            case "delay" -> base.delay(data.getFloat("amount"));', '            case "sustain" -> base.sustain(data.getFloat("offset", 0f), data.getFloat("grow", 0f), data.getFloat("sustain"));', '            case "shorten" -> base.shorten(data.getFloat("amount"));', '            case "curve" -> data.has("interp") ? base.curve(parser.readValue(Interp.class, data.get("interp"))) : base.curve(data.getFloat("offset"), data.getFloat("duration"));', '            default -> throw new RuntimeException("Unknown operation \'" + op + "\', check PartProgress class for a list of methods.");', '        };', '    }']

INPUT_SYMBOLS = ['source_content_parser_parse_progress_op_state_input.base', 'source_content_parser_parse_progress_op_state_input.op', 'source_content_parser_parse_progress_op_state_input.data', 'source_content_parser_parse_progress_op_state_result.progress', 'source_content_parser_parse_progress_op_state_result.throws', 'source_content_parser_parse_progress_op_state_result.error_message', 'source_content_parser_parse_progress_op_state_result.ops']


class C08ContentParserParseProgressOpTests(unittest.TestCase):
    def test_c08_content_parser_parse_progress_op_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.parseProgressOp(PartProgress, String, JsonValue)', ledger['N2807']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2807']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_parse_progress_op_state', ledger['N2807']['godot_owner'])
        self.assertIn('/root/C08ContentParserParseProgressOpProof', ledger['N2807']['runtime_proof'])
        for name in ['test_c08_content_parser_parse_progress_op_registration', 'test_all_c08_content_parser_parse_progress_op_input_evidence_is_exact', 'test_content_parser_parse_progress_op_state', 'test_reference_graph_and_actual_c08_content_parser_parse_progress_op']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2807']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parse_progress_op_state'))
        self.assertTrue(ledger['N2807']['deferred_exprs'])

    def test_all_c08_content_parser_parse_progress_op_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parse_progress_op_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2807']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_parse_progress_op_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_parse_mesh_single_state('), state_text.index('static func source_content_parser_parse_progress_op_state('))
        self.assertLess(state_text.index('static func source_content_parser_parse_progress_op_state('), state_text.index('static func source_content_parser_make_class_state('))
        self.assertIn('static func source_content_parser_parse_progress_op_state(base: Variant, op: String, data: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_parse_progress_op(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserParseProgressOpProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_PARSE_PROGRESS_OP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
