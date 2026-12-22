import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTeamsRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TeamDataActiveProof.gd'

PROOF_KEYS = ['wave_team_waves_true', 'wave_team_no_waves_false', 'cores_true', 'buildings_true', 'neoplastic_units_true', 'non_neoplastic_units_false', 'empty_false', 'bool_not_int']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_team_data_active_state_input.team_data', 'source_team_data_active_state_input.team_id', 'source_team_data_active_state_input.rules', 'source_team_data_active_state_result.active']


class C08TeamDataActiveTests(unittest.TestCase):
    def test_c08_team_data_active_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TeamData.active()', ledger['N2884']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2884']['source_symbols'])
        self.assertIn('SourceTeamsRuntimeState.source_team_data_active_state', ledger['N2884']['godot_owner'])
        self.assertIn('/root/C08TeamDataActiveProof', ledger['N2884']['runtime_proof'])
        for name in ['test_c08_team_data_active_registration', 'test_all_c08_team_data_active_input_evidence_is_exact', 'test_team_data_active_state', 'test_reference_graph_and_actual_c08_team_data_active']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2884']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_data_active_state'))
        self.assertTrue(any('twin-register' in d and 'N2074' in d for d in ledger['N2884']['deferred_exprs']))

    def test_all_c08_team_data_active_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_data_active_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Teams.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2884']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_team_data_active_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_team_data_active_state(', state)
        self.assertLess(state.index('static func source_team_data_active_state('), state.index('static func source_teams_team_data_to_string_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_team_data_active(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TeamDataActiveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TEAM_DATA_ACTIVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
