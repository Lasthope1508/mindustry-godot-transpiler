import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserResolveProof.gd'

PROOF_KEYS = ['content_parser_resolve_delegate_op', 'content_parser_resolve_identity', 'content_parser_resolve_ops_single', 'content_parser_resolve_null_result', 'content_parser_resolve_base_verbatim', 'content_parser_resolve_empty_base', 'content_parser_resolve_def_null', 'content_parser_resolve_result_keys']

EXPECTED_EXPRS = ['    <T> Class<T> resolve(String base){', '        return resolve(base, null);']

INPUT_SYMBOLS = ['source_content_parser_resolve_state_input.base', 'source_content_parser_resolve_state_input.resolved', 'source_content_parser_resolve_state_result.resolved', 'source_content_parser_resolve_state_result.ops']


class C08ContentParserResolveTests(unittest.TestCase):
    def test_c08_content_parser_resolve_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.resolve(String)', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_resolve_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08ContentParserResolveProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_content_parser_resolve_registration', 'test_all_c08_content_parser_resolve_input_evidence_is_exact', 'test_content_parser_resolve_state', 'test_reference_graph_and_actual_c08_content_parser_resolve']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentParserState.source_content_parser_resolve_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_content_parser_resolve_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_resolve_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_resolve_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_content_parser_resolve_state(base: String, resolved: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_content_parser_resolve_state("),
            state.index("static func source_content_parser_resolve_controller_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_resolve(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserResolveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_RESOLVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
