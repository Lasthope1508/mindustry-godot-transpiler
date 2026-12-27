import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PointDefenseWeaponShootProof.gd'

PROOF_KEYS = ['damage_above_bullet_damage_setter', 'damage_equal_removes', 'non_bullet_target_noop', 'mount_null_target_throws', 'bullet_damage_left_to_right', 'effect_throw_cuts_recoil_heat', 'effects_order_and_random', 'recoil_heat_hard_assign']

EXPECTED_EXPRS = ['        if(!(mount.target instanceof Bullet target)) return;', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', '        if(target.damage() > bulletDamage){', '            target.damage(target.damage() - bulletDamage);', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', '        bullet.shootEffect.at(shootX, shootY, rotation, color);', '        bullet.hitEffect.at(target.x, target.y, color);', '        shootSound.at(shootX, shootY, Mathf.random(0.9f, 1.1f));']

INPUT_SYMBOLS = ['source_point_defense_weapon_shoot_state_input.mount_null', 'source_point_defense_weapon_shoot_state_input.mount_target', 'source_point_defense_weapon_shoot_state_input.bullet_null', 'source_point_defense_weapon_shoot_state_input.bullet_damage', 'source_point_defense_weapon_shoot_state_input.unit_null', 'source_point_defense_weapon_shoot_state_input.unit_damage_multiplier', 'source_point_defense_weapon_shoot_state_input.unit_team', 'source_point_defense_weapon_shoot_state_input.unit_damage_result', 'source_point_defense_weapon_shoot_state_input.color', 'source_point_defense_weapon_shoot_state_input.shoot_x', 'source_point_defense_weapon_shoot_state_input.shoot_y', 'source_point_defense_weapon_shoot_state_input.rotation', 'source_point_defense_weapon_shoot_state_input.random_result', 'source_point_defense_weapon_shoot_state_input.beam_effect_null', 'source_point_defense_weapon_shoot_state_input.shoot_effect_null', 'source_point_defense_weapon_shoot_state_input.hit_effect_null', 'source_point_defense_weapon_shoot_state_input.shoot_sound_null', 'source_point_defense_weapon_shoot_state_input.beam_effect_throws', 'source_point_defense_weapon_shoot_state_input.shoot_effect_throws', 'source_point_defense_weapon_shoot_state_input.hit_effect_throws', 'source_point_defense_weapon_shoot_state_input.shoot_sound_throws', 'source_point_defense_weapon_shoot_state_input.mount_recoil', 'source_point_defense_weapon_shoot_state_input.mount_heat', 'source_point_defense_weapon_shoot_state_result.ops', 'source_point_defense_weapon_shoot_state_result.bullet_damage', 'source_point_defense_weapon_shoot_state_result.target_damage_after', 'source_point_defense_weapon_shoot_state_result.target_removed', 'source_point_defense_weapon_shoot_state_result.damage_reads', 'source_point_defense_weapon_shoot_state_result.mount_recoil', 'source_point_defense_weapon_shoot_state_result.mount_heat', 'source_point_defense_weapon_shoot_state_result.thrown_error', 'source_point_defense_weapon_shoot_state_result.thrown_stage']


class C08PointDefenseWeaponShootTests(unittest.TestCase):
    def test_c08_point_defense_weapon_shoot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PointDefenseWeapon.shoot(Unit,WeaponMount,float,float,float)', ledger['N2920']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2920']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_point_defense_weapon_shoot_state', ledger['N2920']['godot_owner'])
        self.assertIn('/root/C08PointDefenseWeaponShootProof', ledger['N2920']['runtime_proof'])
        for name in ['test_c08_point_defense_weapon_shoot_registration', 'test_all_c08_point_defense_weapon_shoot_input_evidence_is_exact', 'test_point_defense_weapon_shoot_state', 'test_reference_graph_and_actual_c08_point_defense_weapon_shoot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2920']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_weapon_shoot_state'))
        self.assertTrue(ledger['N2920']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2920']['deferred_exprs']))

    def test_all_c08_point_defense_weapon_shoot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_weapon_shoot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/PointDefenseWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2920']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_point_defense_weapon_shoot_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_point_defense_weapon_shoot_state(', state)
        self.assertLess(state.index('static func source_point_defense_weapon_check_target_state('), state.index('static func source_point_defense_weapon_shoot_state('))
        self.assertLess(state.index('static func source_point_defense_weapon_shoot_state('), state.index('static func source_repair_beam_weapon_add_stats_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_point_defense_weapon_shoot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PointDefenseWeaponShootProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_POINT_DEFENSE_WEAPON_SHOOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
