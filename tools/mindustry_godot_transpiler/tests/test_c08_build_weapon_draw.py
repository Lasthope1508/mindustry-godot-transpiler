import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BuildWeaponDrawProof.gd'

PROOF_KEYS = ['super_first_gate_closed', 'beam_geometry', 'rotate_false_ignores_mount_rotation', 'mount_null_rotate_explodes', 'mount_null_no_rotate_recoil', 'unit_null_after_super', 'super_throw_cuts_gate', 'beam_throw_no_z_restore']

EXPECTED_EXPRS = ['    public void draw(Unit unit, WeaponMount mount){', '        super.draw(unit, mount);', '        if(unit.activelyBuilding()){', '            float', '            z = Draw.z(),', '            rotation = unit.rotation - 90,', '            weaponRotation  = rotation + (rotate ? mount.rotation : 0),', '            wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', '            wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -mount.recoil),', '            px = wx + Angles.trnsx(weaponRotation, this.shootX, this.shootY),', '            py = wy + Angles.trnsy(weaponRotation, this.shootX, this.shootY);', '            unit.drawBuildingBeam(px, py);', '            Draw.z(z);']

INPUT_SYMBOLS = ['source_build_weapon_draw_state_input.super_throws', 'source_build_weapon_draw_state_input.unit_null', 'source_build_weapon_draw_state_input.actively_building', 'source_build_weapon_draw_state_input.rotate', 'source_build_weapon_draw_state_input.mount_null', 'source_build_weapon_draw_state_input.mount_rotation', 'source_build_weapon_draw_state_input.mount_recoil', 'source_build_weapon_draw_state_input.unit_rotation', 'source_build_weapon_draw_state_input.unit_x', 'source_build_weapon_draw_state_input.unit_y', 'source_build_weapon_draw_state_input.weapon_x', 'source_build_weapon_draw_state_input.weapon_y', 'source_build_weapon_draw_state_input.shoot_x', 'source_build_weapon_draw_state_input.shoot_y', 'source_build_weapon_draw_state_input.prior_z', 'source_build_weapon_draw_state_input.beam_throws', 'source_build_weapon_draw_state_result.ops', 'source_build_weapon_draw_state_result.gate', 'source_build_weapon_draw_state_result.z_saved', 'source_build_weapon_draw_state_result.rotation', 'source_build_weapon_draw_state_result.weapon_rotation', 'source_build_weapon_draw_state_result.wx', 'source_build_weapon_draw_state_result.wy', 'source_build_weapon_draw_state_result.px', 'source_build_weapon_draw_state_result.py', 'source_build_weapon_draw_state_result.z_restored', 'source_build_weapon_draw_state_result.thrown_error', 'source_build_weapon_draw_state_result.thrown_stage']


class C08BuildWeaponDrawTests(unittest.TestCase):
    def test_c08_build_weapon_draw_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BuildWeapon.draw(Unit,WeaponMount)', ledger['N2955']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2955']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_build_weapon_draw_state', ledger['N2955']['godot_owner'])
        self.assertIn('/root/C08BuildWeaponDrawProof', ledger['N2955']['runtime_proof'])
        for name in ['test_c08_build_weapon_draw_registration', 'test_all_c08_build_weapon_draw_input_evidence_is_exact', 'test_build_weapon_draw_state', 'test_reference_graph_and_actual_c08_build_weapon_draw']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2955']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_build_weapon_draw_state'))
        self.assertTrue(ledger['N2955']['deferred_exprs'])
        self.assertTrue(any('owned' in d.lower() for d in ledger['N2955']['deferred_exprs']))

    def test_all_c08_build_weapon_draw_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_build_weapon_draw_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/BuildWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2955']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_build_weapon_draw_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_build_weapon_draw_state(', state)
        self.assertLess(state.index('static func source_build_weapon_update_state('), state.index('static func source_build_weapon_draw_state('))
        self.assertLess(state.index('static func source_build_weapon_draw_state('), state.index('static func source_mine_weapon_update_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_build_weapon_draw(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BuildWeaponDrawProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUILD_WEAPON_DRAW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
