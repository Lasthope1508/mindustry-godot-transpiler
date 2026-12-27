import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BuildWeaponUpdateProof.gd'

PROOF_KEYS = ['building_aims_at_plan', 'front_aim_trns_axis', 'front_aim_rotation_minus_90', 'mount_null_shoot_assign_throws', 'unit_null_after_mount_assigns', 'plan_null_second_call_aim_x_kept', 'super_throws_aim_kept', 'super_update_last']

EXPECTED_EXPRS = ['        mount.shoot = false;', '        mount.rotate = true;', '            mount.aimX = unit.buildPlan().drawx();', '            mount.aimY = unit.buildPlan().drawy();', '            float weaponRotation = unit.rotation - 90 + baseRotation;', '            mount.aimX = unit.x + Angles.trnsx(unit.rotation - 90, x, y) + Angles.trnsx(weaponRotation, this.shootX, this.shootY);', '            mount.aimY = unit.y + Angles.trnsy(unit.rotation - 90, x, y) + Angles.trnsy(weaponRotation, this.shootX, this.shootY);', '        super.update(unit, mount);']

INPUT_SYMBOLS = ['source_build_weapon_update_state_input.unit_null', 'source_build_weapon_update_state_input.mount_null', 'source_build_weapon_update_state_input.mount_shoot', 'source_build_weapon_update_state_input.mount_rotate', 'source_build_weapon_update_state_input.actively_building', 'source_build_weapon_update_state_input.build_plan_first', 'source_build_weapon_update_state_input.build_plan_second', 'source_build_weapon_update_state_input.unit_x', 'source_build_weapon_update_state_input.unit_y', 'source_build_weapon_update_state_input.unit_rotation', 'source_build_weapon_update_state_input.weapon_x', 'source_build_weapon_update_state_input.weapon_y', 'source_build_weapon_update_state_input.shoot_x', 'source_build_weapon_update_state_input.shoot_y', 'source_build_weapon_update_state_input.base_rotation', 'source_build_weapon_update_state_input.mount_aim_x', 'source_build_weapon_update_state_input.mount_aim_y', 'source_build_weapon_update_state_input.super_throws', 'source_build_weapon_update_state_result.ops', 'source_build_weapon_update_state_result.mount_shoot', 'source_build_weapon_update_state_result.mount_rotate', 'source_build_weapon_update_state_result.aim_x', 'source_build_weapon_update_state_result.aim_y', 'source_build_weapon_update_state_result.weapon_rotation', 'source_build_weapon_update_state_result.super_called', 'source_build_weapon_update_state_result.thrown_error', 'source_build_weapon_update_state_result.thrown_stage']


class C08BuildWeaponUpdateTests(unittest.TestCase):
    def test_c08_build_weapon_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BuildWeapon.update(Unit,WeaponMount)', ledger['N2920']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2920']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_build_weapon_update_state', ledger['N2920']['godot_owner'])
        self.assertIn('/root/C08BuildWeaponUpdateProof', ledger['N2920']['runtime_proof'])
        for name in ['test_c08_build_weapon_update_registration', 'test_all_c08_build_weapon_update_input_evidence_is_exact', 'test_build_weapon_update_state', 'test_reference_graph_and_actual_c08_build_weapon_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2920']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_build_weapon_update_state'))
        self.assertTrue(ledger['N2920']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2920']['deferred_exprs']))

    def test_all_c08_build_weapon_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_build_weapon_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/BuildWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2920']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_build_weapon_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_build_weapon_update_state(', state)
        self.assertLess(state.index('static func source_repair_beam_weapon_init_state('), state.index('static func source_build_weapon_update_state('))
        self.assertLess(state.index('static func source_build_weapon_update_state('), state.index('static func source_mine_weapon_update_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_build_weapon_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BuildWeaponUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUILD_WEAPON_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
