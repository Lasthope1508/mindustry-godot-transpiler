import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsRunModFileProof.gd'

PROOF_KEYS = ['scripts_run_mod_file_set_first', 'scripts_run_mod_file_delegate_label', 'scripts_run_mod_file_delegate_wrap_true', 'scripts_run_mod_file_delegate_script_text', 'scripts_run_mod_file_clears_after', 'scripts_run_mod_file_current_null_after', 'scripts_run_mod_file_read_throw_keeps_mod', 'scripts_run_mod_file_mod_identity']

EXPECTED_EXPRS = ['    public void run(LoadedMod mod, Fi file){', '        currentMod = mod;', '        run(file.readString(), mod.name + "/" + file.name(), true);', '        currentMod = null;']

INPUT_SYMBOLS = ['source_scripts_run_mod_file_state_input.mod', 'source_scripts_run_mod_file_state_input.file', 'source_scripts_run_mod_file_state_input.read_throws', 'source_scripts_run_mod_file_state_result.ops', 'source_scripts_run_mod_file_state_result.current_mod_after']


class C08ScriptsRunModFileTests(unittest.TestCase):
    def test_c08_scripts_run_mod_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Scripts.run(LoadedMod, Fi)', ledger['N2768']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2768']['source_symbols'])
        self.assertIn('SourceScriptsState.source_scripts_run_mod_file_state', ledger['N2768']['godot_owner'])
        self.assertIn('/root/C08ScriptsRunModFileProof', ledger['N2768']['runtime_proof'])
        for name in ['test_c08_scripts_run_mod_file_registration', 'test_all_c08_scripts_run_mod_file_input_evidence_is_exact', 'test_scripts_run_mod_file_state', 'test_reference_graph_and_actual_c08_scripts_run_mod_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2768']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceScriptsState.source_scripts_run_mod_file_state'))
        self.assertTrue(ledger['N2768']['deferred_exprs'])

    def test_all_c08_scripts_run_mod_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_run_mod_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2768']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_run_mod_file_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_scripts_run_mod_file_state(', state)
        self.assertLess(state.index("static func source_scripts_get_class_state("), state.index("static func source_scripts_run_mod_file_state("))
        self.assertLess(state.index("static func source_scripts_run_mod_file_state("), state.index("static func source_scripts_run_script_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_run_mod_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsRunModFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_RUN_MOD_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
