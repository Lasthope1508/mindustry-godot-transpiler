import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserOnNewInstanceProof.gd'

PROOF_KEYS = ['content_parser_on_new_instance_object_identity', 'content_parser_on_new_instance_type_identity', 'content_parser_on_new_instance_no_ops', 'content_parser_on_new_instance_null_object', 'content_parser_on_new_instance_null_type', 'content_parser_on_new_instance_not_mutated', 'content_parser_on_new_instance_result_keys', 'content_parser_on_new_instance_ops_is_array']

EXPECTED_EXPRS = ['    void onNewInstance(Object object, Class<?> type){}']

INPUT_SYMBOLS = ['source_content_parser_on_new_instance_state_input.object', 'source_content_parser_on_new_instance_state_input.type', 'source_content_parser_on_new_instance_state_result.object', 'source_content_parser_on_new_instance_state_result.type', 'source_content_parser_on_new_instance_state_result.ops']


class C08ContentParserOnNewInstanceTests(unittest.TestCase):
    def test_c08_content_parser_on_new_instance_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.onNewInstance(Object, Class<?>)', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_on_new_instance_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08ContentParserOnNewInstanceProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_content_parser_on_new_instance_registration', 'test_all_c08_content_parser_on_new_instance_input_evidence_is_exact', 'test_content_parser_on_new_instance_state', 'test_reference_graph_and_actual_c08_content_parser_on_new_instance']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentParserState.source_content_parser_on_new_instance_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_content_parser_on_new_instance_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_on_new_instance_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_on_new_instance_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_content_parser_on_new_instance_state(object: Variant, type: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_content_parser_warn_context_state("),
            state.index("static func source_content_parser_on_new_instance_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_on_new_instance(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserOnNewInstanceProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_ON_NEW_INSTANCE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
