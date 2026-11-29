import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RULES_STATE = ROOT / 'godot-mindustry/src/game/SourceRulesRuntimeState.gd'
WRITE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07TeamRulesWriteProof.gd'

PROOF_KEYS = [
    'write_returns_one_key_envelope',
    'write_omits_null_entries',
    'write_keys_are_team_id_strings',
    'write_preserves_rule_dicts',
    'write_orders_keys_by_team_id',
    'write_empty_teams_writes_empty',
    'write_values_are_independent',
    'write_input_not_mutated',
]


class C07TeamRulesWriteTests(unittest.TestCase):
    def test_c07_team_rules_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2545']['godot_owner'], 'SourceRulesRuntimeState.source_team_rules_write_state')
        # Rules.TeamRules.write(Json) (Rules.java:397-403) is a
        # sparse write: it iterates Team.all (team id ascending)
        # and writes only the non-null entries, keyed by team id
        # as a string (`team.id + ""`), via
        # json.writeValue(team.id + "", values[team.id],
        # TeamRule.class). The GD model is a pure state
        # transform on the sparse frame teams dict (the N2098/
        # N2505 open-dict model: a key absent from the frame IS
        # a null entry in the Java values array): the output is
        # the one-key envelope {"write": {str(team_id):
        # rule_dict}} with only non-null entries, keys in
        # ascending team-id order. The arc serializer
        # json.writeValue is NOT ported -- the rule dicts arrive
        # pre-serialized in the frame and pass through verbatim
        # (duplicated, never aliased). N2505 (Rules.copy)
        # reserved this slice in its deferred_exprs.
        self.assertEqual(
            ledger['N2545']['java_method'],
            'TeamRules.write(Json)',
        )
        self.assertEqual(
            ledger['N2545']['source_symbols'],
            [
                'source_team_rules_write_state_input.teams',
                'source_team_rules_write_state_result.write',
            ],
        )
        for name in ledger['N2545']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/Rules.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_rules_write_state'))
        self.assertEqual(ledger['N2545']['runtime_proof'], '/root/C07TeamRulesWriteProof')
        self.assertEqual(
            ledger['N2545']['tests'],
            [
                'test_c07_team_rules_write_registration',
                'test_all_c07_team_rules_write_input_evidence_is_exact',
                'test_team_rules_write_state',
                'test_reference_graph_and_actual_c07_team_rules_write',
            ],
        )
        self.assertTrue(ledger['N2545']['deferred_exprs'])

    def test_all_c07_team_rules_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2545']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_rules_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Rules.java').read_text(encoding='utf-8')
        for expr in ledger['N2545']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_team_rules_write_state(self):
        rules_state = RULES_STATE.read_text(encoding='utf-8')
        # TeamRules.write(Json) (Rules.java:397-403) writes only
        # the non-null TeamRule entries, keyed by team id as a
        # string, in Team.all (ascending team id) order. GD takes
        # the sparse frame teams dict ({team_id: rule_dict |
        # null}; a missing key IS a null entry) and returns the
        # one-key envelope {"write": {str(team_id): rule_dict}}
        # with only non-null entries, keys sorted ascending
        # numerically, values deep-duplicated so the output
        # never aliases the input frame. The proof drives the
        # write with a sparse teams dict (a null entry, int and
        # string keys, scrambled insertion order) and pins: the
        # envelope has exactly one key, null entries are omitted,
        # keys are team-id strings, rule dicts are preserved,
        # keys come out in ascending team-id order, an empty
        # teams dict writes an empty dict, output values are
        # independent of the input, and the input itself is
        # untouched.
        self.assertIn('static func source_team_rules_write_state(teams: Dictionary) -> Dictionary:', rules_state)
        self.assertIn('return {"write": write}', rules_state)
        # Function order follows Java order: TeamRules.write
        # (Rules.java:397-403) comes after every Rules accessor
        # in Rules.java (the TeamRules class sits at Rules.java:
        # 388, after copy 244 / mode 248 / the 263-317 group),
        # so source_team_rules_write_state sits after
        # source_game_rules_state (N2098) and before
        # source_team_cheating_state (N2099) in this file.
        self.assertLess(
            rules_state.index('static func source_game_rules_state('),
            rules_state.index('static func source_team_rules_write_state('),
        )
        self.assertLess(
            rules_state.index('static func source_team_rules_write_state('),
            rules_state.index('static func source_team_cheating_state('),
        )
        # The proof drives the write with a synthetic sparse
        # teams dict (no live tick, no game state, no Json
        # object): null entries are omitted, keys are team-id
        # strings in ascending order, rule dicts are preserved
        # and independent, an empty dict writes empty, and the
        # input is never mutated.
        proof = WRITE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_team_rules_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07TeamRulesWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_TEAM_RULES_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
