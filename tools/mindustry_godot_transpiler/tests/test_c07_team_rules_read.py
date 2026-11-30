import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RULES_STATE = ROOT / 'godot-mindustry/src/game/SourceRulesRuntimeState.gd'
READ_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07TeamRulesReadProof.gd'

PROOF_KEYS = [
    'read_returns_one_key_envelope',
    'read_overlays_data_entries',
    'read_overwrites_whole_rule',
    'read_keeps_absent_keys',
    'read_applies_no_arg_ctor_defaults',
    'read_derelict_branch_not_applied',
    'read_parses_string_keys',
    'read_mutates_input_in_place',
]


class C07TeamRulesReadTests(unittest.TestCase):
    def test_c07_team_rules_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2546']['godot_owner'], 'SourceRulesRuntimeState.source_team_rules_read_state')
        # Rules.TeamRules.read(Json, JsonValue) (Rules.java:406-410)
        # is a conditional mutator (overlay, NO clear first): for
        # each JsonValue in jsonData it assigns
        # values[Integer.parseInt(value.name)] =
        # json.readValue(TeamRule.class, value) -- each data entry
        # OVERWRITES teams[int(key)] wholesale (no per-field
        # merge); keys absent from the data stay untouched. The
        # GD model overlays a data dict {str(team_id): rule_dict}
        # onto the existing sparse teams frame (the N2098/N2505
        # open-dict model) and returns the one-key envelope
        # {"read": teams} -- the same frame object, mutated in
        # place (the N2504 SpawnGroup.read precedent). Arc
        # readValue fills missing fields from the no-arg ctor
        # TeamRule() field initializers (Rules.java:324-372, 24
        # fields), so a rule dict missing keys gets the full
        # defaults; the derelict branch of TeamRule(Team)
        # (Rules.java:376-381) does NOT apply on read -- only
        # get() (N2547) applies it.
        self.assertEqual(
            ledger['N2546']['java_method'],
            'TeamRules.read(Json, JsonValue)',
        )
        self.assertEqual(
            ledger['N2546']['source_symbols'],
            [
                'source_team_rules_read_state_input.teams',
                'source_team_rules_read_state_input.data',
                'source_team_rules_read_state_result.read',
            ],
        )
        for name in ledger['N2546']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/Rules.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_rules_read_state'))
        self.assertEqual(ledger['N2546']['runtime_proof'], '/root/C07TeamRulesReadProof')
        self.assertEqual(
            ledger['N2546']['tests'],
            [
                'test_c07_team_rules_read_registration',
                'test_all_c07_team_rules_read_input_evidence_is_exact',
                'test_team_rules_read_state',
                'test_reference_graph_and_actual_c07_team_rules_read',
            ],
        )
        self.assertTrue(ledger['N2546']['deferred_exprs'])

    def test_all_c07_team_rules_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2546']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_rules_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Rules.java').read_text(encoding='utf-8')
        for expr in ledger['N2546']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_team_rules_read_state(self):
        rules_state = RULES_STATE.read_text(encoding='utf-8')
        # TeamRules.read(Json, JsonValue) (Rules.java:406-410)
        # overlays the data dict onto the existing sparse teams
        # frame: each data entry overwrites teams[int(key)]
        # wholesale (no per-field merge) with the 24-field
        # no-arg-ctor defaults filled in for missing keys; keys
        # absent from the data stay untouched; the derelict
        # branch never applies on read. The proof drives the
        # read with a sparse teams frame and a data dict (a
        # wholesale overwrite, a new team, a derelict team, a
        # string key and an int key) and pins: the envelope has
        # exactly one key, data entries land in the frame, the
        # overwritten rule loses its old field values to the
        # defaults, absent teams stay untouched, all 24 defaults
        # are applied, the derelict branch stays off, string
        # keys parse to int keys, and the input frame itself is
        # mutated in place.
        self.assertIn('static func source_team_rules_read_state(teams: Dictionary, data: Dictionary) -> Dictionary:', rules_state)
        self.assertIn('return {"read": teams}', rules_state)
        # Function order follows Java order: TeamRules.read
        # (Rules.java:406-410) comes right after TeamRules.write
        # (Rules.java:397-403, N2545) inside the TeamRules class
        # (Rules.java:388), so source_team_rules_read_state sits
        # after source_team_rules_write_state (N2545) and before
        # source_team_cheating_state (N2099) in this file.
        self.assertLess(
            rules_state.index('static func source_team_rules_write_state('),
            rules_state.index('static func source_team_rules_read_state('),
        )
        self.assertLess(
            rules_state.index('static func source_team_rules_read_state('),
            rules_state.index('static func source_team_cheating_state('),
        )
        # The proof drives the read with a synthetic sparse
        # teams frame plus a data dict (no live tick, no game
        # state, no Json object): overlay semantics, wholesale
        # overwrite, no-arg-ctor defaults, derelict branch off,
        # string-key parsing, in-place mutation.
        proof = READ_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_team_rules_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07TeamRulesReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_TEAM_RULES_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
