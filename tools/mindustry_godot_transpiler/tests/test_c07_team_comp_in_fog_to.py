import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RULES_STATE = ROOT / 'godot-mindustry/src/game/SourceRulesRuntimeState.gd'
IN_FOG_TO_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07TeamCompInFogToProof.gd'

PROOF_KEYS = [
    'in_fog_to_visible',
    'in_fog_to_hidden',
    'in_fog_to_same_team',
    'in_fog_to_same_team_ignores_visibility',
    'in_fog_to_same_team_null_visibility',
    'in_fog_to_ignores_position',
    'in_fog_to_idempotent',
    'in_fog_to_returns_only_one_key',
]


class C07TeamCompInFogToTests(unittest.TestCase):
    def test_c07_team_comp_in_fog_to_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2495']['godot_owner'], 'SourceRulesRuntimeState.source_team_comp_in_fog_to_state')
        # TeamComp.inFogTo(Team) (TeamComp.java:21-23):
        #     /** @return whether the center of this entity
        #         is visible to the viewing team. */
        #     boolean inFogTo(Team viewer){
        #         return this.team != viewer && !fogControl.isVisible(viewer, x, y);
        #     }
        # Package-private; the last TeamComp method. The
        # callee FogControl.isVisible(viewer, x, y)
        # (FogControl.java:113-115, `return
        # isVisibleTile(team, World.toTile(x),
        # World.toTile(y));`) is NOT ported, so its
        # result arrives as the precomputed is_visible
        # input (the precomputed-input precedent: N2477
        # buildRotation, N2488 coloredName, N2489
        # closestCore, N2490 closestEnemyCore, N2491
        # core). Short-circuit `&&`: team == viewer
        # returns false WITHOUT consulting isVisible --
        # the GD returns false before reading the
        # input, so a null (missing) is_visible is
        # accepted in that branch. Teams are compared
        # by team_id (the N2099 cheating precedent).
        # The `x` / `y` / `team` of the call are the
        # entity's own fields (TeamComp.java:13, 15),
        # so they arrive as evidence inputs. The
        # declaration line also appears in 7 other
        # inFogTo slices of other classes (N592/N593/
        # N594, N1096/N1097/N1098, N1844 UnitComp,
        # whose body differs) -- a generic signature
        # collision only, not a twin-register.
        self.assertEqual(
            ledger['N2495']['java_method'],
            'TeamComp.inFogTo(Team)',
        )
        self.assertEqual(
            ledger['N2495']['source_symbols'],
            [
                'source_team_comp_in_fog_to_state_input.x',
                'source_team_comp_in_fog_to_state_input.y',
                'source_team_comp_in_fog_to_state_input.team_id',
                'source_team_comp_in_fog_to_state_input.viewer_team_id',
                'source_team_comp_in_fog_to_state_input.is_visible',
                'source_team_comp_in_fog_to_state_result.in_fog_to',
            ],
        )
        for name in ledger['N2495']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/entities/comp/TeamComp.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_comp_in_fog_to_state'))
        self.assertEqual(ledger['N2495']['runtime_proof'], '/root/C07TeamCompInFogToProof')
        self.assertEqual(
            ledger['N2495']['tests'],
            [
                'test_c07_team_comp_in_fog_to_registration',
                'test_all_c07_team_comp_in_fog_to_input_evidence_is_exact',
                'test_team_comp_in_fog_to_state',
                'test_reference_graph_and_actual_c07_team_comp_in_fog_to',
            ],
        )
        self.assertTrue(ledger['N2495']['deferred_exprs'])

    def test_all_c07_team_comp_in_fog_to_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2495']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_team_comp_in_fog_to_state'))
        slice_sources = {
            'core/src/mindustry/entities/comp/TeamComp.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2495']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_team_comp_in_fog_to_state(self):
        rules = RULES_STATE.read_text(encoding='utf-8')
        # TeamComp.inFogTo(Team) (TeamComp.java:21-23) is
        # `return this.team != viewer &&
        # !fogControl.isVisible(viewer, x, y);` -- the
        # callee result arrives precomputed as the
        # is_visible input, so the GD negates it when
        # the teams differ, and short-circuits to false
        # when team_id == viewer_team_id without
        # reading is_visible at all (null accepted in
        # that branch). Teams compared by id.
        self.assertIn('static func source_team_comp_in_fog_to_state(x: float, y: float, team_id: int, viewer_team_id: int, is_visible: Variant) -> Dictionary:', rules)
        self.assertIn('return {"in_fog_to": false}', rules)
        self.assertIn('return {"in_fog_to": not bool(is_visible)}', rules)
        # Function order follows Java order: inFogTo()
        # (TeamComp.java:21-23) comes before core()
        # (:27-29) and after cheating() (:17-19), so
        # source_team_comp_in_fog_to_state sits
        # between source_team_cheating_state and
        # source_team_comp_core_state in this file.
        self.assertLess(
            rules.index('static func source_team_cheating_state('),
            rules.index('static func source_team_comp_in_fog_to_state('),
        )
        self.assertLess(
            rules.index('static func source_team_comp_in_fog_to_state('),
            rules.index('static func source_team_comp_core_state('),
        )
        # The proof drives the pure function with
        # synthetic inputs (no live tick, no game
        # state): visible to the viewer -> not in
        # fog, hidden -> in fog, same team -> false
        # regardless of the visibility value (even
        # null, proving the short-circuit never
        # consults isVisible), position is evidence
        # only, idempotence, and exactly one result
        # key.
        proof = IN_FOG_TO_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_team_comp_in_fog_to(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07TeamCompInFogToProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_TEAM_COMP_IN_FOG_TO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
