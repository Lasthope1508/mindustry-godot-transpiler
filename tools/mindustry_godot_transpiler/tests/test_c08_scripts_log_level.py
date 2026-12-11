import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsLogLevelProof.gd'

PROOF_KEYS = ['level_kept', 'format_exact', 'source_kept', 'message_kept', 'warn_level_kept', 'four_keys', 'format_is_string', 'empty_source_kept']

EXPECTED_EXPRS = ['public class Scripts implements Disposable{', '    public void log(LogLevel level, String source, String message){', '        Log.log(level, "[@]: @", source, message);']

INPUT_SYMBOLS = ['source_scripts_log_level_input.level', 'source_scripts_log_level_input.source', 'source_scripts_log_level_input.message', 'source_scripts_log_level_result.level', 'source_scripts_log_level_result.format', 'source_scripts_log_level_result.source', 'source_scripts_log_level_result.message']


class C08ScriptsLogLevelTests(unittest.TestCase):
    def test_c08_scripts_log_level_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Scripts.log(LogLevel, String, String)', ledger['N2698']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2698']['source_symbols'])
        self.assertIn('SourceScriptsState.source_scripts_log_level_state', ledger['N2698']['godot_owner'])
        self.assertIn('/root/C08ScriptsLogLevelProof', ledger['N2698']['runtime_proof'])
        for name in ['test_c08_scripts_log_level_registration', 'test_all_c08_scripts_log_level_input_evidence_is_exact', 'test_scripts_log_level_state', 'test_reference_graph_and_actual_c08_scripts_log_level']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2698']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_log_level_state'))
        self.assertTrue(ledger['N2698']['deferred_exprs'])

    def test_all_c08_scripts_log_level_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_log_level_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2698']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_log_level_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_scripts_log_level_state(level: String, source: String, message: String) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_scripts_log_state'), state_text.index('static func source_scripts_log_level_state'))
        self.assertLess(state_text.index('static func source_scripts_log_level_state'), state_text.index('static func source_scripts_new_floats_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_log_level(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsLogLevelProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_LOG_LEVEL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
