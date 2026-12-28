import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RepairBeamWeaponDrawProof.gd'

PROOF_KEYS = ['super_first_cast_before_can_shoot', 'gate_closed_no_beam', 'beam_args_and_width', 'controllable_nulls_target', 'mount_null_explodes_at_rotation', 'wrong_mount_cast', 'unit_null_after_cast', 'beam_throw_no_z_restore']

EXPECTED_EXPRS = ['        if(unit.canShoot()){', '            float', '                weaponRotation = unit.rotation - 90,', '                wx = unit.x + Angles.trnsx(weaponRotation, x, y),', '                wy = unit.y + Angles.trnsy(weaponRotation, x, y),', '                z = Draw.z();', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', '            laser, laserEnd, laserTop, laserTopEnd);']

INPUT_SYMBOLS = ['source_repair_beam_weapon_draw_state_input.super_throws', 'source_repair_beam_weapon_draw_state_input.unit_null', 'source_repair_beam_weapon_draw_state_input.mount_null', 'source_repair_beam_weapon_draw_state_input.mount_is_heal', 'source_repair_beam_weapon_draw_state_input.can_shoot', 'source_repair_beam_weapon_draw_state_input.unit_rotation', 'source_repair_beam_weapon_draw_state_input.unit_x', 'source_repair_beam_weapon_draw_state_input.unit_y', 'source_repair_beam_weapon_draw_state_input.weapon_x', 'source_repair_beam_weapon_draw_state_input.weapon_y', 'source_repair_beam_weapon_draw_state_input.mount_rotation', 'source_repair_beam_weapon_draw_state_input.shoot_y', 'source_repair_beam_weapon_draw_state_input.unit_id', 'source_repair_beam_weapon_draw_state_input.mount_target', 'source_repair_beam_weapon_draw_state_input.mount_target_sized', 'source_repair_beam_weapon_draw_state_input.controllable', 'source_repair_beam_weapon_draw_state_input.unit_team', 'source_repair_beam_weapon_draw_state_input.heal_strength', 'source_repair_beam_weapon_draw_state_input.pulse_stroke', 'source_repair_beam_weapon_draw_state_input.pulse_radius', 'source_repair_beam_weapon_draw_state_input.beam_width', 'source_repair_beam_weapon_draw_state_input.width_sin_scl', 'source_repair_beam_weapon_draw_state_input.width_sin_mag', 'source_repair_beam_weapon_draw_state_input.time', 'source_repair_beam_weapon_draw_state_input.heal_last_end', 'source_repair_beam_weapon_draw_state_input.heal_offset', 'source_repair_beam_weapon_draw_state_input.laser_color', 'source_repair_beam_weapon_draw_state_input.laser_top_color', 'source_repair_beam_weapon_draw_state_input.laser', 'source_repair_beam_weapon_draw_state_input.laser_end', 'source_repair_beam_weapon_draw_state_input.laser_top', 'source_repair_beam_weapon_draw_state_input.laser_top_end', 'source_repair_beam_weapon_draw_state_input.prior_z', 'source_repair_beam_weapon_draw_state_input.beam_throws', 'source_repair_beam_weapon_draw_state_result.ops', 'source_repair_beam_weapon_draw_state_result.can_shoot', 'source_repair_beam_weapon_draw_state_result.weapon_rotation', 'source_repair_beam_weapon_draw_state_result.wx', 'source_repair_beam_weapon_draw_state_result.wy', 'source_repair_beam_weapon_draw_state_result.z_saved', 'source_repair_beam_weapon_draw_state_result.beam_angle', 'source_repair_beam_weapon_draw_state_result.beam_target', 'source_repair_beam_weapon_draw_state_result.beam_width_value', 'source_repair_beam_weapon_draw_state_result.z_restored', 'source_repair_beam_weapon_draw_state_result.thrown_error', 'source_repair_beam_weapon_draw_state_result.thrown_stage']


class C08RepairBeamWeaponDrawTests(unittest.TestCase):
    def test_c08_repair_beam_weapon_draw_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RepairBeamWeapon.draw(Unit,WeaponMount)', ledger['N2955']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2955']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_repair_beam_weapon_draw_state', ledger['N2955']['godot_owner'])
        self.assertIn('/root/C08RepairBeamWeaponDrawProof', ledger['N2955']['runtime_proof'])
        for name in ['test_c08_repair_beam_weapon_draw_registration', 'test_all_c08_repair_beam_weapon_draw_input_evidence_is_exact', 'test_repair_beam_weapon_draw_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_draw']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2955']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_draw_state'))
        self.assertTrue(ledger['N2955']['deferred_exprs'])
        self.assertTrue(any('owned' in d.lower() for d in ledger['N2955']['deferred_exprs']))

    def test_all_c08_repair_beam_weapon_draw_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_draw_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/RepairBeamWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2955']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_repair_beam_weapon_draw_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_repair_beam_weapon_draw_state(', state)
        self.assertLess(state.index('static func source_repair_beam_weapon_update_state('), state.index('static func source_repair_beam_weapon_draw_state('))
        self.assertLess(state.index('static func source_repair_beam_weapon_draw_state('), state.index('static func source_repair_beam_weapon_init_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_repair_beam_weapon_draw(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RepairBeamWeaponDrawProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_REPAIR_BEAM_WEAPON_DRAW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
