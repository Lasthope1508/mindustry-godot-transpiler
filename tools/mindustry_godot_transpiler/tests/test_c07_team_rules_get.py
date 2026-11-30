import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RULES_STATE = ROOT / 'godot-mindustry/src/game/SourceRulesRuntimeState.gd'
GET_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07TeamRulesGetProof.gd'

PROOF_KEYS = [
    'get_returns_two_key_envelope',
    'get_returns_existing_rule_unchanged',
    'get_creates_rule_with_defaults',
    'get_writes_created_rule_into_teams',
    'get_applies_derelict_branch',
    'get_no_derelict_branch_for_other_teams',
    'get_existing_rule_ignores_derelict_flag',
    'get_second_call_returns_same_rule',
]


class C07TeamRulesGetTests(unittest.TestCase):
    def test_c07_team_rules_get_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2547']['godot_owner'], 'SourceRulesRuntimeState.source_team_rules_get_state')
        # Rules.TeamRules.get(Team) (Rules.java:391-394) is a
        # lazy get-or-create MUTATOR: TeamRule out =
        # values[team.id]; return out == null ?
        # (values[team.id] = new TeamRule(team)) : out. An
        # existing entry is returned unchanged and the frame is
        # left alone; an absent entry is created from the
        # 24-field no-arg-ctor defaults (Rules.java:324-372),
        # with the derelict branch of TeamRule(Team)
        # (Rules.java:376-381, protectCores/checkPlacement =
        # false for Team.derelict) applied only here, then
        # written into teams[team.id] and returned. The GD
        # model takes the sparse teams frame (the N2098/N2505
        # open-dict model) plus team_id and team_is_derelict
        # and returns {"rule": ..., "teams": ...} (the updated
        # frame). TWIN-REGISTER: the return line is an
        # exact_expr of N2099 (TeamComp.cheating) and N2107
        # (PowerGraph.update), both of which quoted it only as
        # dependency evidence and never ported get() as a GD
        # function; main thread approved the twin-register
        # 2026-11-30 (the N2474 shape).
        self.assertEqual(
            ledger['N2547']['java_method'],
            'TeamRules.get(Team)',
        )
        self.assertEqual(
            ledger['N2547']['source_symbols'],
            [
                'source_team_rules_get_state_input.teams',
                'source_team_rules_get_state_input.team_id',
                'source_team_rules_get_state_input.team_is_derelict',
                'source_team_rules_get_state_result.rule',
                'source_team_rules_get_state_result.teams',
            ],
        )
        for name in ledger['N2547']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/Rules.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_rules_get_state'))
        self.assertEqual(ledger['N2547']['runtime_proof'], '/root/C07TeamRulesGetProof')
        self.assertEqual(
            ledger['N2547']['tests'],
            [
                'test_c07_team_rules_get_registration',
                'test_all_c07_team_rules_get_input_evidence_is_exact',
                'test_team_rules_get_state',
                'test_reference_graph_and_actual_c07_team_rules_get',
            ],
        )
        self.assertTrue(ledger['N2547']['deferred_exprs'])

    def test_all_c07_team_rules_get_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2547']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_rules_get_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Rules.java').read_text(encoding='utf-8')
        for expr in ledger['N2547']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_team_rules_get_state(self):
        rules_state = RULES_STATE.read_text(encoding='utf-8')
        # TeamRules.get(Team) (Rules.java:391-394) is lazy
        # get-or-create: an existing entry is returned
        # unchanged (frame untouched); an absent entry is
        # created with the 24-field defaults and the
        # derelict branch applied only when team_is_derelict
        # is true, then written into teams[team_id]. The
        # proof drives the get with a sparse teams frame (an
        # existing int-keyed rule, an existing string-keyed
        # rule, an absent derelict team, an absent other
        # team) and pins: the two-key envelope, the existing
        # rule returned unchanged, the created rule carrying
        # all 24 defaults, the created rule stored in the
        # frame, the derelict branch on for team 0 and off
        # for other teams, the derelict flag ignored for an
        # existing rule, and the second call returning the
        # same stored rule.
        self.assertIn('static func source_team_rules_get_state(teams: Dictionary, team_id: int, team_is_derelict: bool) -> Dictionary:', rules_state)
        self.assertIn('return {"rule": rule, "teams": teams}', rules_state)
        # Function order follows Java order: TeamRules.get
        # (Rules.java:391-394) comes before TeamRules.write
        # (Rules.java:397-403, N2545) inside the TeamRules
        # class (Rules.java:388), so source_team_rules_get_state
        # sits before source_team_rules_write_state (N2545) and
        # source_team_rules_read_state (N2546) in this file.
        self.assertLess(
            rules_state.index('static func source_team_rules_get_state('),
            rules_state.index('static func source_team_rules_write_state('),
        )
        self.assertLess(
            rules_state.index('static func source_team_rules_write_state('),
            rules_state.index('static func source_team_rules_read_state('),
        )
        # The proof drives the get with a synthetic sparse
        # teams frame (no live tick, no game state): existing
        # entries returned as-is, absent entries created with
        # the 24-field defaults, the derelict branch applied
        # only on creation for derelict, the created rule
        # stored in the frame, and the second call returning
        # the same stored rule.
        proof = GET_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_team_rules_get(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07TeamRulesGetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_TEAM_RULES_GET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
