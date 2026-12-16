import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsRunConsoleProof.gd'

PROOF_KEYS = ['console_null_undefined', 'console_object_array_tostring', 'console_int_array_tostring', 'console_float_array_tostring', 'console_native_array_tostring', 'console_java_object_unwrap', 'console_throw_error_format', 'console_tostring_null']

EXPECTED_EXPRS = ['    public String runConsole(String text){', '            Object o = context.evaluateString(scope, text, "console.js", 1);', '            if(o instanceof NativeJavaObject n) o = n.unwrap();', '            else if(o instanceof NativeArray arr) o = Arrays.toString(arr.toArray());', '            return getError(t, false);']

INPUT_SYMBOLS = ['source_scripts_run_console_state_input.text', 'source_scripts_run_console_state_input.eval_result', 'source_scripts_run_console_state_input.eval_throws', 'source_scripts_run_console_state_result.ops', 'source_scripts_run_console_state_result.result']


class C08ScriptsRunConsoleTests(unittest.TestCase):
    def test_c08_scripts_run_console_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Scripts.runConsole(String)', ledger['N2809']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2809']['source_symbols'])
        self.assertIn('SourceScriptsState.source_scripts_run_console_state', ledger['N2809']['godot_owner'])
        self.assertIn('/root/C08ScriptsRunConsoleProof', ledger['N2809']['runtime_proof'])
        for name in ['test_c08_scripts_run_console_registration', 'test_all_c08_scripts_run_console_input_evidence_is_exact', 'test_scripts_run_console_state', 'test_reference_graph_and_actual_c08_scripts_run_console']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2809']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_run_console_state'))
        self.assertTrue(ledger['N2809']['deferred_exprs'])

    def test_all_c08_scripts_run_console_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_run_console_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2809']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_run_console_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_scripts_has_errored_state('), state_text.index('static func source_scripts_run_console_state('))
        self.assertLess(state_text.index('static func source_scripts_run_console_state('), state_text.index('static func source_scripts_get_error_state('))
        self.assertIn('static func source_scripts_run_console_state(text: String, eval_result: Dictionary, eval_throws: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_run_console(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsRunConsoleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_RUN_CONSOLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
