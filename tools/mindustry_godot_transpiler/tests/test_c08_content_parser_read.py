import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserReadProof.gd'

PROOF_KEYS = ['read_capture_content', 'read_capture_mod_file', 'read_queued_run', 'read_post_ops_with_content', 'read_post_ops_null_content', 'read_ops_reads_add', 'read_capture_identity', 'read_null_context_allowed']

EXPECTED_EXPRS = ['public class ContentParser{', '    private void read(Runnable run){', '        Content cont = currentContent;', '        LoadedMod mod = currentMod;', '        Fi file = currentFile;', '        reads.add(() -> {', '            this.currentFile = file;', '            this.currentMod = mod;', '            this.currentContent = cont;', '            run.run();', '            if(cont != null){', '                toBeParsed.remove(cont);', '                checkNullFields(cont);', '            }', '        });', '    }']

INPUT_SYMBOLS = ['source_content_parser_read_state_input.current_content', 'source_content_parser_read_state_input.current_mod', 'source_content_parser_read_state_input.current_file', 'source_content_parser_read_state_input.run_name', 'source_content_parser_read_state_result.capture', 'source_content_parser_read_state_result.post_ops', 'source_content_parser_read_state_result.ops']


class C08ContentParserReadTests(unittest.TestCase):
    def test_c08_content_parser_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.read(Runnable)', ledger['N2788']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2788']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_read_state', ledger['N2788']['godot_owner'])
        self.assertIn('/root/C08ContentParserReadProof', ledger['N2788']['runtime_proof'])
        for name in ['test_c08_content_parser_read_registration', 'test_all_c08_content_parser_read_input_evidence_is_exact', 'test_content_parser_read_state', 'test_reference_graph_and_actual_c08_content_parser_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2788']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_state'))
        self.assertTrue(ledger['N2788']['deferred_exprs'])

    def test_all_c08_content_parser_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2788']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_read_bundle_state('), state_text.index('static func source_content_parser_read_state('))
        self.assertLess(state_text.index('static func source_content_parser_read_state('), state_text.index('static func source_content_parser_init_state('))
        self.assertIn('static func source_content_parser_read_state(current_content: Variant, current_mod: Variant, current_file: Variant, run_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
