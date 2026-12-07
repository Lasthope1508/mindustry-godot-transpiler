import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_STATE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
HAS_ERRORED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsHasErroredProof.gd'

PROOF_KEYS = [
    'has_errored_returns_true_when_errored',
    'has_errored_returns_false_when_not_errored',
    'has_errored_result_is_bool',
    'has_errored_is_bool_not_int',
    'has_errored_returns_one_key_envelope',
    'has_errored_result_has_has_errored_key',
    'has_errored_deterministic',
    'has_errored_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean hasErrored(){',
    '        return errored;',
    'public class Scripts implements Disposable{',
]


class C08ScriptsHasErroredTests(unittest.TestCase):
    def test_c08_scripts_has_errored_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Scripts.hasErrored() (Scripts.java:40-42)
        # is the third of the three bundled Tier A
        # singles of N2610 (C8-26 SLOT-A5):
        #     public boolean hasErrored(){
        #         return errored;
        #     }
        # The frame carries the precomputed errored
        # field (Scripts.java:21, `private boolean
        # errored;`) and returns it in a one-key
        # envelope.
        self.assertIn(
            'Scripts.hasErrored()',
            ledger['N2610']['java_method'],
        )
        self.assertIn(
            'source_scripts_has_errored_state_result.has_errored',
            ledger['N2610']['source_symbols'],
        )
        self.assertIn(
            'SourceScriptsState.source_scripts_has_errored_state',
            ledger['N2610']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ScriptsHasErroredProof',
            ledger['N2610']['runtime_proof'],
        )
        for name in [
            'test_c08_scripts_has_errored_registration',
            'test_all_c08_scripts_has_errored_input_evidence_is_exact',
            'test_scripts_has_errored_state',
            'test_reference_graph_and_actual_c08_scripts_has_errored',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2610']['tests'])
        for symbol_name in [
            'source_scripts_has_errored_state_result.has_errored',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_has_errored_state'))
        self.assertTrue(ledger['N2610']['deferred_exprs'])

    def test_all_c08_scripts_has_errored_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_scripts_has_errored_state_input.errored',
            'source_scripts_has_errored_state_result.has_errored',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_has_errored_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2610']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_has_errored_state(self):
        scripts_state = SCRIPTS_STATE.read_text(encoding='utf-8')
        # Scripts.hasErrored() (Scripts.java:40-42)
        # returns the errored field -- the frame
        # carries it precomputed and the GD function
        # returns it in a one-key envelope. The GD
        # function is the only function in the new
        # SourceScriptsState.gd file.
        self.assertIn('static func source_scripts_has_errored_state(errored: bool) -> Dictionary:', scripts_state)
        self.assertIn('return {"has_errored": errored}', scripts_state)
        # The proof drives both branches of the
        # errored bool and pins a real bool result.
        proof = HAS_ERRORED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_has_errored(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsHasErroredProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_HAS_ERRORED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
