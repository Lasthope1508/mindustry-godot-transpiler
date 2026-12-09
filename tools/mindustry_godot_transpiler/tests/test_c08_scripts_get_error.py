import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsGetErrorProof.gd'

PROOF_KEYS = ['get_error_with_message', 'get_error_null_message', 'get_error_empty_message', 'get_error_log_ignored', 'get_error_one_key_envelope', 'get_error_result_is_string', 'get_error_deterministic', 'get_error_stateless_across_calls']

EXPECTED_EXPRS = ['    private String getError(Throwable t, boolean log){', '        if(log) Log.err(t);', '        return t.getClass().getSimpleName() + (t.getMessage() == null ? "" : ": " + t.getMessage());', 'public class Scripts implements Disposable{']


class C08ScriptsGetErrorTests(unittest.TestCase):
    def test_c08_scripts_get_error_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Scripts.getError(Throwable, boolean) (mod/Scripts.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Scripts.getError(Throwable, boolean)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_scripts_get_error_state_input.class_name_value', 'source_scripts_get_error_state_input.message', 'source_scripts_get_error_state_input.log', 'source_scripts_get_error_state_result.error']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceScriptsState.source_scripts_get_error_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ScriptsGetErrorProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_scripts_get_error_registration', 'test_all_c08_scripts_get_error_input_evidence_is_exact', 'test_scripts_get_error_state', 'test_reference_graph_and_actual_c08_scripts_get_error']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_scripts_get_error_state_input.class_name_value', 'source_scripts_get_error_state_input.message', 'source_scripts_get_error_state_input.log', 'source_scripts_get_error_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_get_error_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_scripts_get_error_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_scripts_get_error_state_input.class_name_value', 'source_scripts_get_error_state_input.message', 'source_scripts_get_error_state_input.log', 'source_scripts_get_error_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_get_error_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_get_error_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Scripts.getError(Throwable, boolean) (mod/Scripts.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_scripts_get_error_state(class_name_value: String, message: Variant, log: bool) -> Dictionary:', state_text)
        self.assertIn('return {"error": class_name_value + ("" if message == null else ": " + str(message))}', state_text)
        self.assertLess(state_text.index('static func source_scripts_has_errored_state'), state_text.index('static func source_scripts_get_error_state'))
        self.assertLess(state_text.index('static func source_scripts_get_error_state'), state_text.index('static func source_scripts_new_floats_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_get_error(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsGetErrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_GET_ERROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
