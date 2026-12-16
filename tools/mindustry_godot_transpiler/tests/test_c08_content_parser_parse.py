import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserParseProof.gd'

PROOF_KEYS = ['parse_happy_path_ops', 'parse_json_hash_escaped', 'parse_non_json_ext_no_escape', 'parse_not_object_throws', 'parse_no_parser_throws', 'parse_located_skips_mod', 'parse_locate_short_circuit', 'parse_throw_keeps_context']

EXPECTED_EXPRS = ['    public Content parse(LoadedMod mod, String name, String json, Fi file, ContentType type) throws Exception{', '        checkInit();', '        if(file.extension().equals("json")){', '            json = json.replace("#", "\\\\#");', '        currentFile = file;', '        currentMod = mod;', '        var rawValue = parser.fromJson(null, Jval.read(json).toString(Jformat.plain));', '        if(!(rawValue instanceof JsonValue value)) throw new SerializationException("Content JSON must be an object, not a single value.");', '        if(!parsers.containsKey(type)){', '            throw new SerializationException("No parsers for content type \'" + type + "\'");', '        boolean located = allowPatching && locate(type, name) != null;', '        Content c = parsers.get(type).parse(mod.name, name, value);', '        c.minfo.sourceFile = file;', '        toBeParsed.add(c);', '        if(!located){', '            c.minfo.mod = mod;', '        currentMod = null;', '        currentFile = null;', '        return c;']

INPUT_SYMBOLS = ['source_content_parser_parse_state_input.mod_name', 'source_content_parser_parse_state_input.name', 'source_content_parser_parse_state_input.json', 'source_content_parser_parse_state_input.file_name', 'source_content_parser_parse_state_input.file_extension', 'source_content_parser_parse_state_input.type_name', 'source_content_parser_parse_state_input.raw_is_json_value', 'source_content_parser_parse_state_input.parser_registered', 'source_content_parser_parse_state_input.allow_patching', 'source_content_parser_parse_state_input.located_content', 'source_content_parser_parse_state_input.parsed_content', 'source_content_parser_parse_state_result.result', 'source_content_parser_parse_state_result.json_transformed', 'source_content_parser_parse_state_result.located', 'source_content_parser_parse_state_result.locate_checked', 'source_content_parser_parse_state_result.throws', 'source_content_parser_parse_state_result.error_message', 'source_content_parser_parse_state_result.minfo_mod_set', 'source_content_parser_parse_state_result.current_mod_after', 'source_content_parser_parse_state_result.current_file_after', 'source_content_parser_parse_state_result.ops']


class C08ContentParserParseTests(unittest.TestCase):
    def test_c08_content_parser_parse_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.parse(LoadedMod,String,String,Fi,ContentType)', ledger['N2822']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2822']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_parse_state', ledger['N2822']['godot_owner'])
        self.assertIn('/root/C08ContentParserParseProof', ledger['N2822']['runtime_proof'])
        for name in ['test_c08_content_parser_parse_registration', 'test_all_c08_content_parser_parse_input_evidence_is_exact', 'test_content_parser_parse_state', 'test_reference_graph_and_actual_c08_content_parser_parse']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2822']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parse_state'))
        self.assertTrue(ledger['N2822']['deferred_exprs'])

    def test_all_c08_content_parser_parse_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parse_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2822']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_parse_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_finish_parsing_state('), state_text.index('static func source_content_parser_parse_state('))
        self.assertLess(state_text.index('static func source_content_parser_parse_state('), state_text.index('static func source_content_parser_check_init_state('))
        self.assertIn('static func source_content_parser_parse_state(mod_name: String, name: String, json: String, file_name: String, file_extension: String, type_name: String, raw_is_json_value: bool, parser_registered: bool, allow_patching: bool, located_content: Variant, parsed_content: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_parse(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserParseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_PARSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
