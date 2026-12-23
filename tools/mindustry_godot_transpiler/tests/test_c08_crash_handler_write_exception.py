import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CrashHandlerWriteExceptionProof.gd'

PROOF_KEYS = ['text_passthrough', 'ops_no_close_flush', 'null_exception_throws', 'empty_text', 'multiline_text_preserved', 'writer_before_print_order', 'unicode_text_preserved', 'null_ops_exact']

EXPECTED_EXPRS = ['    private static String writeException(Throwable e){', '        StringWriter sw = new StringWriter();', '        PrintWriter pw = new PrintWriter(sw);', '        e.printStackTrace(pw);', '        return sw.toString();']

INPUT_SYMBOLS = ['source_crash_handler_write_exception_state_input.exception_present', 'source_crash_handler_write_exception_state_input.stack_trace_text', 'source_crash_handler_write_exception_state_result.text', 'source_crash_handler_write_exception_state_result.threw', 'source_crash_handler_write_exception_state_result.ops']


class C08CrashHandlerWriteExceptionTests(unittest.TestCase):
    def test_c08_crash_handler_write_exception_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CrashHandler.writeException(Throwable)', ledger['N2907']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2907']['source_symbols'])
        self.assertIn('SourceNetState.source_crash_handler_write_exception_state', ledger['N2907']['godot_owner'])
        self.assertIn('/root/C08CrashHandlerWriteExceptionProof', ledger['N2907']['runtime_proof'])
        for name in ['test_c08_crash_handler_write_exception_registration', 'test_all_c08_crash_handler_write_exception_input_evidence_is_exact', 'test_crash_handler_write_exception_state', 'test_reference_graph_and_actual_c08_crash_handler_write_exception']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2907']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_crash_handler_write_exception_state'))
        self.assertTrue(ledger['N2907']['deferred_exprs'])
        self.assertTrue(any('PrintWriter' in d for d in ledger['N2907']['deferred_exprs']))

    def test_all_c08_crash_handler_write_exception_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_write_exception_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/CrashHandler.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2907']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_crash_handler_write_exception_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_crash_handler_write_exception_state(', state)
        self.assertLess(state.index('static func source_crash_handler_get_matches_state('), state.index('static func source_crash_handler_write_exception_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_crash_handler_write_exception(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CrashHandlerWriteExceptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CRASH_HANDLER_WRITE_EXCEPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
