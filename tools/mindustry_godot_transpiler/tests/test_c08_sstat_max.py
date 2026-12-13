import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SStatMaxProof.gd'

PROOF_KEYS = ['max_greater_sets', 'max_equal_no_set', 'max_less_no_set', 'max_set_calls_shape', 'max_achievement_triggered', 'max_name_amount_echoed', 'max_did_set_is_bool', 'max_input_achievements_unmutated']
EXPECTED_EXPRS = ['public enum SStat{', '    public void max(int amount){', '        if(amount > get()){', '            set(amount);']
SYMBOLS = ['source_sstat_max_state_input.name', 'source_sstat_max_state_input.amount', 'source_sstat_max_state_input.current_value', 'source_sstat_max_state_input.achievements', 'source_sstat_max_state_input.ui_present', 'source_sstat_max_state_input.consolefrag_present', 'source_sstat_max_state_input.console_shown', 'source_sstat_max_state_input.username', 'source_sstat_max_state_result.name', 'source_sstat_max_state_result.amount', 'source_sstat_max_state_result.current_value', 'source_sstat_max_state_result.did_set', 'source_sstat_max_state_result.throws', 'source_sstat_max_state_result.calls', 'source_sstat_max_state_result.achievements']


class C08SStatMaxTests(unittest.TestCase):
    def test_c08_sstat_max_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SStat.max(int)', ledger['N2738']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2738']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_sstat_max_state', ledger['N2738']['godot_owner'])
        self.assertIn('/root/C08SStatMaxProof', ledger['N2738']['runtime_proof'])
        for name in ['test_c08_sstat_max_registration', 'test_all_c08_sstat_max_input_evidence_is_exact', 'test_sstat_max_state', 'test_reference_graph_and_actual_c08_sstat_max']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2738']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameServiceState.source_sstat_max_state'))
        self.assertTrue(ledger['N2738']['deferred_exprs'])

    def test_all_c08_sstat_max_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_sstat_max_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/SStat.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2738']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sstat_max_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_sstat_max_state(', state)
        self.assertIn('source_sstat_set_state(', state)
        self.assertLess(state.index('static func source_achievement_is_achieved_state('), state.index('static func source_sstat_max_state('))
        self.assertLess(state.index('static func source_sstat_max_state('), state.index('static func source_sstat_set_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sstat_max(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SStatMaxProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08S_STAT_MAX_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
