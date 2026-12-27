import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RepairBeamWeaponUpdateProof.gd'

PROOF_KEYS = ['auto_strength_effect_heal', 'manual_limit_raycast_snap', 'cone_turns_off_can_shoot', 'super_cast_null_order', 'bullet_null_after_sub', 'effect_timer_gating', 'effect_throw_keeps_timer', 'fraction_recent_formula']

EXPECTED_EXPRS = ['    public void update(Unit unit, WeaponMount mount){', '        super.update(unit, mount);', '        weaponRotation = unit.rotation - 90,', '        wx = unit.x + Angles.trnsx(weaponRotation, x, y),', '        wy = unit.y + Angles.trnsy(weaponRotation, x, y);', '        HealBeamMount heal = (HealBeamMount)mount;', '        boolean canShoot = mount.shoot;', '        if(!autoTarget){', '            heal.target = null;', '                heal.lastEnd.set(heal.aimX, heal.aimY);', '                if(!rotate && !Angles.within(Angles.angle(wx, wy, heal.aimX, heal.aimY), unit.rotation, shootCone)){', '                    canShoot = false;', '            heal.lastEnd.sub(wx, wy).limit(range()).add(wx, wy);', '            if(targetBuildings){', '                World.raycastEachWorld(wx, wy, heal.lastEnd.x, heal.lastEnd.y, (x, y) -> {', '                    var build = Vars.world.build(x, y);', '                    if(build != null && build.team == unit.team && build.damaged()){', '                        heal.target = build;', '                        heal.lastEnd.set(x * tilesize, y * tilesize);', '        heal.strength = Mathf.lerpDelta(heal.strength, Mathf.num(autoTarget ? mount.target != null : canShoot), 0.2f);', '        if(canShoot && mount.target instanceof Building b && b.damaged() && (heal.effectTimer += Time.delta) >= reload){', '            healEffect.at(b.x, b.y, 0f, healColor, b.block);', '            heal.effectTimer = 0f;', '        if(canShoot && mount.target instanceof Healthc u){', '            float baseAmount = repairSpeed * heal.strength * Time.delta + fractionRepairSpeed * heal.strength * Time.delta * u.maxHealth() / 100f;', '            u.heal((u instanceof Building b && b.wasRecentlyDamaged() ? recentDamageMultiplier : 1f) * baseAmount);']

INPUT_SYMBOLS = ['source_repair_beam_weapon_update_state_input.super_throws', 'source_repair_beam_weapon_update_state_input.unit_null', 'source_repair_beam_weapon_update_state_input.unit_x', 'source_repair_beam_weapon_update_state_input.unit_y', 'source_repair_beam_weapon_update_state_input.unit_rotation', 'source_repair_beam_weapon_update_state_input.unit_team', 'source_repair_beam_weapon_update_state_input.weapon_x', 'source_repair_beam_weapon_update_state_input.weapon_y', 'source_repair_beam_weapon_update_state_input.mount_null', 'source_repair_beam_weapon_update_state_input.mount_is_heal', 'source_repair_beam_weapon_update_state_input.mount_shoot', 'source_repair_beam_weapon_update_state_input.mount_target', 'source_repair_beam_weapon_update_state_input.auto_target', 'source_repair_beam_weapon_update_state_input.rotate', 'source_repair_beam_weapon_update_state_input.shoot_cone', 'source_repair_beam_weapon_update_state_input.heal_target', 'source_repair_beam_weapon_update_state_input.heal_aim_x', 'source_repair_beam_weapon_update_state_input.heal_aim_y', 'source_repair_beam_weapon_update_state_input.heal_last_end_x', 'source_repair_beam_weapon_update_state_input.heal_last_end_y', 'source_repair_beam_weapon_update_state_input.bullet_null', 'source_repair_beam_weapon_update_state_input.bullet_range', 'source_repair_beam_weapon_update_state_input.target_buildings', 'source_repair_beam_weapon_update_state_input.target_units', 'source_repair_beam_weapon_update_state_input.raycast_builds', 'source_repair_beam_weapon_update_state_input.heal_strength', 'source_repair_beam_weapon_update_state_input.heal_effect_timer', 'source_repair_beam_weapon_update_state_input.time_delta', 'source_repair_beam_weapon_update_state_input.reload', 'source_repair_beam_weapon_update_state_input.heal_effect_null', 'source_repair_beam_weapon_update_state_input.heal_color', 'source_repair_beam_weapon_update_state_input.heal_effect_throws', 'source_repair_beam_weapon_update_state_input.heal_throws', 'source_repair_beam_weapon_update_state_input.repair_speed', 'source_repair_beam_weapon_update_state_input.fraction_repair_speed', 'source_repair_beam_weapon_update_state_input.recent_damage_multiplier', 'source_repair_beam_weapon_update_state_result.ops', 'source_repair_beam_weapon_update_state_result.weapon_rotation', 'source_repair_beam_weapon_update_state_result.wx', 'source_repair_beam_weapon_update_state_result.wy', 'source_repair_beam_weapon_update_state_result.can_shoot', 'source_repair_beam_weapon_update_state_result.heal_target', 'source_repair_beam_weapon_update_state_result.last_end_x', 'source_repair_beam_weapon_update_state_result.last_end_y', 'source_repair_beam_weapon_update_state_result.aim_angle', 'source_repair_beam_weapon_update_state_result.within_result', 'source_repair_beam_weapon_update_state_result.raycast_cells', 'source_repair_beam_weapon_update_state_result.strength', 'source_repair_beam_weapon_update_state_result.strength_num', 'source_repair_beam_weapon_update_state_result.effect_timer', 'source_repair_beam_weapon_update_state_result.effect_fired', 'source_repair_beam_weapon_update_state_result.base_amount', 'source_repair_beam_weapon_update_state_result.heal_amount', 'source_repair_beam_weapon_update_state_result.thrown_error', 'source_repair_beam_weapon_update_state_result.thrown_stage']


class C08RepairBeamWeaponUpdateTests(unittest.TestCase):
    def test_c08_repair_beam_weapon_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RepairBeamWeapon.update(Unit,WeaponMount)', ledger['N2925']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2925']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_repair_beam_weapon_update_state', ledger['N2925']['godot_owner'])
        self.assertIn('/root/C08RepairBeamWeaponUpdateProof', ledger['N2925']['runtime_proof'])
        for name in ['test_c08_repair_beam_weapon_update_registration', 'test_all_c08_repair_beam_weapon_update_input_evidence_is_exact', 'test_repair_beam_weapon_update_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2925']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_update_state'))
        self.assertTrue(ledger['N2925']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2925']['deferred_exprs']))

    def test_all_c08_repair_beam_weapon_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/RepairBeamWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2925']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_repair_beam_weapon_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_repair_beam_weapon_update_state(', state)
        self.assertLess(state.index('static func source_repair_beam_weapon_shoot_state('), state.index('static func source_repair_beam_weapon_update_state('))
        self.assertLess(state.index('static func source_repair_beam_weapon_update_state('), state.index('static func source_repair_beam_weapon_init_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_repair_beam_weapon_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RepairBeamWeaponUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_REPAIR_BEAM_WEAPON_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
