import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsRunScriptProof.gd'

PROOF_KEYS = ['scripts_run_script_init_first', 'scripts_run_script_init_text', 'scripts_run_script_wrapped_text', 'scripts_run_script_unwrapped_text', 'scripts_run_script_no_mod_no_init', 'scripts_run_script_success_true', 'scripts_run_script_throw_false_and_log', 'scripts_run_script_init_throw_skips_script']

EXPECTED_EXPRS = ['    private boolean run(String script, String file, boolean wrap){', '        try{', '            if(currentMod != null){', '                context.evaluateString(scope, "modName = \\"" + currentMod.name + "\\"\\nscriptName = \\"" + file + "\\"", "initscript.js", 1);', '            context.evaluateString(scope, wrap ? "(function(){\'use strict\';\\n" + script + "\\n})();" : script, file, 0);', '            return true;', '        }catch(Throwable t){', '            log(LogLevel.err, file, getError(t, true));', '            return false;']

INPUT_SYMBOLS = ['source_scripts_run_script_state_input.script', 'source_scripts_run_script_state_input.file', 'source_scripts_run_script_state_input.wrap', 'source_scripts_run_script_state_input.current_mod', 'source_scripts_run_script_state_input.throw_stage', 'source_scripts_run_script_state_input.error_class', 'source_scripts_run_script_state_input.error_message', 'source_scripts_run_script_state_result.ops', 'source_scripts_run_script_state_result.result']


class C08ScriptsRunScriptTests(unittest.TestCase):
    def test_c08_scripts_run_script_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Scripts.run(String, String, boolean)', ledger['N2768']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2768']['source_symbols'])
        self.assertIn('SourceScriptsState.source_scripts_run_script_state', ledger['N2768']['godot_owner'])
        self.assertIn('/root/C08ScriptsRunScriptProof', ledger['N2768']['runtime_proof'])
        for name in ['test_c08_scripts_run_script_registration', 'test_all_c08_scripts_run_script_input_evidence_is_exact', 'test_scripts_run_script_state', 'test_reference_graph_and_actual_c08_scripts_run_script']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2768']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceScriptsState.source_scripts_run_script_state'))
        self.assertTrue(ledger['N2768']['deferred_exprs'])

    def test_all_c08_scripts_run_script_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_run_script_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2768']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_run_script_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_scripts_run_script_state(', state)
        self.assertLess(state.index("static func source_scripts_run_mod_file_state("), state.index("static func source_scripts_run_script_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_run_script(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsRunScriptProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_RUN_SCRIPT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
