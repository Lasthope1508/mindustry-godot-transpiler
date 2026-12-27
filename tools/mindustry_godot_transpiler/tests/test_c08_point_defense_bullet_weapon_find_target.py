import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PointDefenseBulletWeaponFindTargetProof.gd'

PROOF_KEYS = ['intersect_box_uses_raw_range', 'air_ground_shooty_ignored', 'filter_excludes_team_hittable_air_only', 'damage_weight_can_go_negative', 'tie_later_bullet_wins', 'no_candidate_returns_null', 'null_unit_empty_list_no_throw', 'null_type_and_null_bullet_throw_in_filter']

EXPECTED_EXPRS = ['        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);']

INPUT_SYMBOLS = ['source_point_defense_bullet_weapon_find_target_state_input.unit_null', 'source_point_defense_bullet_weapon_find_target_state_input.unit_team', 'source_point_defense_bullet_weapon_find_target_state_input.x', 'source_point_defense_bullet_weapon_find_target_state_input.y', 'source_point_defense_bullet_weapon_find_target_state_input.target_range', 'source_point_defense_bullet_weapon_find_target_state_input.air', 'source_point_defense_bullet_weapon_find_target_state_input.ground', 'source_point_defense_bullet_weapon_find_target_state_input.damage_target_weight', 'source_point_defense_bullet_weapon_find_target_state_input.bullets', 'source_point_defense_bullet_weapon_find_target_state_result.ops', 'source_point_defense_bullet_weapon_find_target_state_result.intersect_box', 'source_point_defense_bullet_weapon_find_target_state_result.evaluated', 'source_point_defense_bullet_weapon_find_target_state_result.passed_tokens', 'source_point_defense_bullet_weapon_find_target_state_result.scores', 'source_point_defense_bullet_weapon_find_target_state_result.result', 'source_point_defense_bullet_weapon_find_target_state_result.result_score', 'source_point_defense_bullet_weapon_find_target_state_result.thrown_error', 'source_point_defense_bullet_weapon_find_target_state_result.thrown_stage', 'source_point_defense_bullet_weapon_find_target_state_result.thrown_index']


class C08PointDefenseBulletWeaponFindTargetTests(unittest.TestCase):
    def test_c08_point_defense_bullet_weapon_find_target_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PointDefenseBulletWeapon.findTarget(Unit,float,float,float,boolean,boolean)', ledger['N2918']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2918']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_point_defense_bullet_weapon_find_target_state', ledger['N2918']['godot_owner'])
        self.assertIn('/root/C08PointDefenseBulletWeaponFindTargetProof', ledger['N2918']['runtime_proof'])
        for name in ['test_c08_point_defense_bullet_weapon_find_target_registration', 'test_all_c08_point_defense_bullet_weapon_find_target_input_evidence_is_exact', 'test_point_defense_bullet_weapon_find_target_state', 'test_reference_graph_and_actual_c08_point_defense_bullet_weapon_find_target']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2918']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_bullet_weapon_find_target_state'))
        self.assertTrue(ledger['N2918']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2918']['deferred_exprs']))

    def test_all_c08_point_defense_bullet_weapon_find_target_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_bullet_weapon_find_target_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/PointDefenseBulletWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2918']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_point_defense_bullet_weapon_find_target_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_point_defense_bullet_weapon_find_target_state(', state)
        self.assertLess(state.index('static func source_weapon_to_string_state('), state.index('static func source_point_defense_bullet_weapon_find_target_state('))
        self.assertLess(state.index('static func source_point_defense_bullet_weapon_find_target_state('), state.index('static func source_point_defense_bullet_weapon_check_target_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_point_defense_bullet_weapon_find_target(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PointDefenseBulletWeaponFindTargetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_POINT_DEFENSE_BULLET_WEAPON_FIND_TARGET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
