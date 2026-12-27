import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PointDefenseBulletWeaponCheckTargetProof.gd'

PROOF_KEYS = ['valid_enemy_bullet_returns_false', 'within_false_short_circuits', 'same_team_invalid', 'non_bullet_short_circuits_type', 'null_type_invalid_no_throw', 'non_hittable_invalid', 'null_target_throws_at_within', 'null_unit_throws_inside_within']

EXPECTED_EXPRS = ['        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);']

INPUT_SYMBOLS = ['source_point_defense_bullet_weapon_check_target_state_input.unit_null', 'source_point_defense_bullet_weapon_check_target_state_input.unit_team', 'source_point_defense_bullet_weapon_check_target_state_input.target', 'source_point_defense_bullet_weapon_check_target_state_input.x', 'source_point_defense_bullet_weapon_check_target_state_input.y', 'source_point_defense_bullet_weapon_check_target_state_input.target_range', 'source_point_defense_bullet_weapon_check_target_state_result.ops', 'source_point_defense_bullet_weapon_check_target_state_result.within_result', 'source_point_defense_bullet_weapon_check_target_state_result.team_read', 'source_point_defense_bullet_weapon_check_target_state_result.type_read', 'source_point_defense_bullet_weapon_check_target_state_result.hittable_read', 'source_point_defense_bullet_weapon_check_target_state_result.valid', 'source_point_defense_bullet_weapon_check_target_state_result.result', 'source_point_defense_bullet_weapon_check_target_state_result.thrown_error', 'source_point_defense_bullet_weapon_check_target_state_result.thrown_stage']


class C08PointDefenseBulletWeaponCheckTargetTests(unittest.TestCase):
    def test_c08_point_defense_bullet_weapon_check_target_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PointDefenseBulletWeapon.checkTarget(Unit,Teamc,float,float,float)', ledger['N2918']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2918']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_point_defense_bullet_weapon_check_target_state', ledger['N2918']['godot_owner'])
        self.assertIn('/root/C08PointDefenseBulletWeaponCheckTargetProof', ledger['N2918']['runtime_proof'])
        for name in ['test_c08_point_defense_bullet_weapon_check_target_registration', 'test_all_c08_point_defense_bullet_weapon_check_target_input_evidence_is_exact', 'test_point_defense_bullet_weapon_check_target_state', 'test_reference_graph_and_actual_c08_point_defense_bullet_weapon_check_target']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2918']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_bullet_weapon_check_target_state'))
        self.assertTrue(ledger['N2918']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2918']['deferred_exprs']))

    def test_all_c08_point_defense_bullet_weapon_check_target_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_bullet_weapon_check_target_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/PointDefenseBulletWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2918']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_point_defense_bullet_weapon_check_target_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_point_defense_bullet_weapon_check_target_state(', state)
        self.assertLess(state.index('static func source_point_defense_bullet_weapon_find_target_state('), state.index('static func source_point_defense_bullet_weapon_check_target_state('))
        self.assertLess(state.index('static func source_point_defense_bullet_weapon_check_target_state('), state.index('static func source_point_defense_bullet_weapon_handle_bullet_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_point_defense_bullet_weapon_check_target(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PointDefenseBulletWeaponCheckTargetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_POINT_DEFENSE_BULLET_WEAPON_CHECK_TARGET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
