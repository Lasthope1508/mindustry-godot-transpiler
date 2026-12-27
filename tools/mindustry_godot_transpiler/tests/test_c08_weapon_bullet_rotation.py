import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponBulletRotationProof.gd'

PROOF_KEYS = ['rotate_adds_unit_and_mount_no_base', 'rotate_negative_angles_no_normalize', 'rotate_mount_null_npe_mount_rotation', 'rotate_unit_null_npe_unit_rotation', 'fixed_leg_formula_straight_aim', 'fixed_leg_angle_offsets_no_normalize', 'fixed_mount_null_npe_aim_before_unit', 'fixed_unit_null_after_angle_computed']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_weapon_bullet_rotation_state_input.rotate', 'source_weapon_bullet_rotation_state_input.unit_null', 'source_weapon_bullet_rotation_state_input.unit_rotation', 'source_weapon_bullet_rotation_state_input.unit_x', 'source_weapon_bullet_rotation_state_input.unit_y', 'source_weapon_bullet_rotation_state_input.mount_null', 'source_weapon_bullet_rotation_state_input.mount_rotation', 'source_weapon_bullet_rotation_state_input.mount_aim_x', 'source_weapon_bullet_rotation_state_input.mount_aim_y', 'source_weapon_bullet_rotation_state_input.bullet_x', 'source_weapon_bullet_rotation_state_input.bullet_y', 'source_weapon_bullet_rotation_state_input.base_rotation', 'source_weapon_bullet_rotation_state_result.bullet_rotation', 'source_weapon_bullet_rotation_state_result.angle_bullet_to_aim', 'source_weapon_bullet_rotation_state_result.angle_unit_to_aim', 'source_weapon_bullet_rotation_state_result.base_rotation_added', 'source_weapon_bullet_rotation_state_result.bullet_position_read', 'source_weapon_bullet_rotation_state_result.aim_read', 'source_weapon_bullet_rotation_state_result.thrown_error', 'source_weapon_bullet_rotation_state_result.thrown_stage']


class C08WeaponBulletRotationTests(unittest.TestCase):
    def test_c08_weapon_bullet_rotation_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.bulletRotation(Unit,WeaponMount,float,float)', ledger['N2916']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2916']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_bullet_rotation_state', ledger['N2916']['godot_owner'])
        self.assertIn('/root/C08WeaponBulletRotationProof', ledger['N2916']['runtime_proof'])
        for name in ['test_c08_weapon_bullet_rotation_registration', 'test_all_c08_weapon_bullet_rotation_input_evidence_is_exact', 'test_weapon_bullet_rotation_state', 'test_reference_graph_and_actual_c08_weapon_bullet_rotation']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2916']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_bullet_rotation_state'))
        self.assertTrue(ledger['N2916']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d.lower() for d in ledger['N2916']['deferred_exprs']))
        self.assertTrue(any('N838' in d and 'N862' in d and 'N2541' in d for d in ledger['N2916']['deferred_exprs']))

    def test_all_c08_weapon_bullet_rotation_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_bullet_rotation_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2916']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_bullet_rotation_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_bullet_rotation_state(', state)
        self.assertLess(state.index('static func source_weapon_check_target_state('), state.index('static func source_weapon_bullet_rotation_state('))
        self.assertLess(state.index('static func source_weapon_bullet_rotation_state('), state.index('static func source_weapon_cooldown_time_defaults_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_bullet_rotation(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponBulletRotationProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_BULLET_ROTATION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
