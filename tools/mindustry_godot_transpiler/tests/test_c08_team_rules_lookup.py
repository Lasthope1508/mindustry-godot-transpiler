import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTeamsRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TeamRulesLookupProof.gd'

PROOF_KEYS = ['tr_existing_identity', 'tr_existing_not_created', 'tr_lazy_create_null_slot', 'tr_created_stored', 'tr_second_lookup_same', 'tr_derelict_flags_false', 'tr_non_derelict_flags_true', 'tr_out_of_range_error']

EXPECTED_EXPRS = ['    public TeamRule rules(){', '        return state.rules.teams.get(this);']

INPUT_SYMBOLS = ['source_team_rules_lookup_state_input.team_id', 'source_team_rules_lookup_state_input.values', 'source_team_rules_lookup_state_input.team', 'source_team_rules_lookup_state_result.team_rule', 'source_team_rules_lookup_state_result.created', 'source_team_rules_lookup_state_result.values', 'source_team_rules_lookup_state_result.error']


class TeamRulesLookupTests(unittest.TestCase):
    def test_c08_team_rules_lookup_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Team.rules()', ledger['N2816']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2816']['source_symbols'])
        self.assertIn('SourceTeamsRuntimeState.source_team_rules_lookup_state', ledger['N2816']['godot_owner'])
        self.assertIn('/root/C08TeamRulesLookupProof', ledger['N2816']['runtime_proof'])
        for name in ['test_c08_team_rules_lookup_registration', 'test_all_c08_team_rules_lookup_input_evidence_is_exact', 'test_team_rules_lookup_state', 'test_reference_graph_and_actual_c08_team_rules_lookup']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2816']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_rules_lookup_state'))
        self.assertTrue(ledger['N2816']['deferred_exprs'])

    def test_all_c08_team_rules_lookup_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_rules_lookup_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Team.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2816']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_team_rules_lookup_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_team_get_state('), state_text.index('static func source_team_rules_lookup_state('))
        self.assertLess(state_text.index('static func source_team_rules_lookup_state('), state_text.index('static func source_team_localized_state('))
        self.assertIn('static func source_team_rules_lookup_state(team_id: int, values: Array, team: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_team_rules_lookup(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TeamRulesLookupProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TEAM_RULES_LOOKUP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
