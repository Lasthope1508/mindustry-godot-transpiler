import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserParserProof.gd'

PROOF_KEYS = ['content_parser_parser_binds_type',
'content_parser_parser_binds_constructor',
'content_parser_parser_returns_dict',
'content_parser_parser_block_type',
'content_parser_parser_liquid_type',
'content_parser_parser_distinct_types',
'content_parser_parser_parser_keys',
'content_parser_parser_idempotent']

EXPECTED_EXPRS = ['    private <T extends Content> TypeParser<T> parser(ContentType type, Func<String, T> constructor){',
'        return (mod, name, value) -> {',
'            if(allowPatching && locate(type, name) != null){',
'                item = constructor.get(mod + "-" + name);',
'            currentContent = item;',
'            read(() -> readFields(item, value));',
'            return item;',
'public class ContentParser{']

INPUT_SYMBOLS = ['source_content_parser_parser_input.type_name', 'source_content_parser_parser_input.constructor_name', 'source_content_parser_parser_result.parser']


class C08ContentParserParserTests(unittest.TestCase):
    def test_c08_content_parser_parser_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentParser.parser(ContentType, Func)
        # (core/src/mindustry/mod/ContentParser.java) is the single
        # method of N2649 (batch C8-34,
        # C8-29 SLOT-C3, Tier C,
        # the ContentParser.parser factory single):
        #     private <T extends Content> TypeParser<T> parser(ContentType type, Func<String, T> constructor){
        #         return (mod, name, value) -> {
        #             T item;
        #             if(allowPatching && locate(type, name) != null){
        #                 item = (T)locate(type, name);
        #                 readBundle(type, name, value);
        #             }else{
        #                 readBundle(type, name, value);
        #                 item = constructor.get(mod + "-" + name);
        #             }
        #             currentContent = item;
        #             read(() -> readFields(item, value));
        #             return item;
        #         };
        #     }
        self.assertIn(
            'ContentParser.parser(ContentType, Func)',
            ledger['N2649']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2649']['source_symbols'])
        self.assertIn(
            'SourceContentParserState.source_content_parser_parser_state',
            ledger['N2649']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentParserParserProof',
            ledger['N2649']['runtime_proof'],
        )
        for name in ['test_c08_content_parser_parser_registration', 'test_all_c08_content_parser_parser_input_evidence_is_exact', 'test_content_parser_parser_state', 'test_reference_graph_and_actual_c08_content_parser_parser']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2649']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parser_state'))
        self.assertTrue(ledger['N2649']['deferred_exprs'])

    def test_all_c08_content_parser_parser_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parser_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2649']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_parser_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # ContentParser.parser(ContentType, Func)
        # (core/src/mindustry/mod/ContentParser.java:923-935)
        # Frame (main-thread decision, factory frame):
        # GD ports the factory act of CREATING a parser --
        # the returned dict binds the ContentType name and
        # the constructor name. The lambda body
        # (locate/readBundle/construct/readFields) is an
        # anonymous method with no own jm; it belongs to
        # the ContentParser C pool for later batches and
        # is NOT ported here.
        for line in [
'static func source_content_parser_parser_state(type_name: String, constructor_name: String) -> Dictionary:',
'\treturn {"parser": {"content_type": type_name, "constructor": constructor_name}}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_parser(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserParserProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_PARSER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
