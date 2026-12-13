import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SStatAddProof.gd'

PROOF_KEYS = ['add_delegates_set_with_sum', 'add_calls_prefix_order', 'add_negative_amount', 'add_int32_wrap', 'add_own_stat_sees_new_value', 'add_no_achievements', 'add_throws_stops_loop', 'add_input_unmutated']
EXPECTED_EXPRS = ['public enum SStat{', '    public void add(int amount){', '        set(get() + amount);']
SYMBOLS = ['source_sstat_add_state_input.name', 'source_sstat_add_state_input.amount', 'source_sstat_add_state_input.current_value', 'source_sstat_add_state_input.achievements', 'source_sstat_add_state_input.ui_present', 'source_sstat_add_state_input.consolefrag_present', 'source_sstat_add_state_input.console_shown', 'source_sstat_add_state_input.username', 'source_sstat_add_state_result.name', 'source_sstat_add_state_result.amount', 'source_sstat_add_state_result.current_value', 'source_sstat_add_state_result.new_value', 'source_sstat_add_state_result.throws', 'source_sstat_add_state_result.calls', 'source_sstat_add_state_result.achievements']


class C08SStatAddTests(unittest.TestCase):
    def test_c08_sstat_add_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SStat.add(int)', ledger['N2739']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2739']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_sstat_add_state', ledger['N2739']['godot_owner'])
        self.assertIn('/root/C08SStatAddProof', ledger['N2739']['runtime_proof'])
        for name in ['test_c08_sstat_add_registration', 'test_all_c08_sstat_add_input_evidence_is_exact', 'test_sstat_add_state', 'test_reference_graph_and_actual_c08_sstat_add']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2739']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameServiceState.source_sstat_add_state'))
        self.assertTrue(ledger['N2739']['deferred_exprs'])

    def test_all_c08_sstat_add_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_sstat_add_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/SStat.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2739']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sstat_add_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_sstat_add_state(', state)
        self.assertIn('source_sstat_set_state(', state)
        self.assertLess(state.index('static func source_sstat_set_state('), state.index('static func source_sstat_add_state('))
        self.assertLess(state.index('static func source_sstat_add_state('), state.index('static func source_sstat_add_one_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sstat_add(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SStatAddProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08S_STAT_ADD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
