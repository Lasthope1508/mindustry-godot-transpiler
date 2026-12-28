import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MineWeaponDrawProof.gd'

PROOF_KEYS = ['super_first_gate_closed', 'beam_geometry_sy_absin', 'rotate_false_ignores_mount_rotation', 'mount_null_rotate_explodes', 'mount_null_no_rotate_recoil', 'unit_null_after_super', 'type_null_after_geometry', 'beam_throw_no_z_restore']

EXPECTED_EXPRS = ['            float', '                z = Draw.z(),', '                rotation = unit.rotation - 90,', '                weaponRotation  = rotation + (rotate ? mount.rotation : 0),', '                wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', '                wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -mount.recoil),', '                sY = shootY + Mathf.absin(Time.time, 1.1f, 0.5f),', '                px = wx + Angles.trnsx(weaponRotation, shootX, sY),', '                py = wy + Angles.trnsy(weaponRotation, shootX, sY);', '            unit.type.drawMiningBeam(unit, px, py);']

INPUT_SYMBOLS = ['source_mine_weapon_draw_state_input.super_throws', 'source_mine_weapon_draw_state_input.unit_null', 'source_mine_weapon_draw_state_input.mining', 'source_mine_weapon_draw_state_input.rotate', 'source_mine_weapon_draw_state_input.mount_null', 'source_mine_weapon_draw_state_input.mount_rotation', 'source_mine_weapon_draw_state_input.mount_recoil', 'source_mine_weapon_draw_state_input.unit_rotation', 'source_mine_weapon_draw_state_input.unit_x', 'source_mine_weapon_draw_state_input.unit_y', 'source_mine_weapon_draw_state_input.weapon_x', 'source_mine_weapon_draw_state_input.weapon_y', 'source_mine_weapon_draw_state_input.shoot_x', 'source_mine_weapon_draw_state_input.shoot_y', 'source_mine_weapon_draw_state_input.time', 'source_mine_weapon_draw_state_input.unit_type_null', 'source_mine_weapon_draw_state_input.prior_z', 'source_mine_weapon_draw_state_input.beam_throws', 'source_mine_weapon_draw_state_result.ops', 'source_mine_weapon_draw_state_result.gate', 'source_mine_weapon_draw_state_result.z_saved', 'source_mine_weapon_draw_state_result.rotation', 'source_mine_weapon_draw_state_result.weapon_rotation', 'source_mine_weapon_draw_state_result.wx', 'source_mine_weapon_draw_state_result.wy', 'source_mine_weapon_draw_state_result.s_y', 'source_mine_weapon_draw_state_result.px', 'source_mine_weapon_draw_state_result.py', 'source_mine_weapon_draw_state_result.z_restored', 'source_mine_weapon_draw_state_result.thrown_error', 'source_mine_weapon_draw_state_result.thrown_stage']


class C08MineWeaponDrawTests(unittest.TestCase):
    def test_c08_mine_weapon_draw_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MineWeapon.draw(Unit,WeaponMount)', ledger['N2955']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2955']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_mine_weapon_draw_state', ledger['N2955']['godot_owner'])
        self.assertIn('/root/C08MineWeaponDrawProof', ledger['N2955']['runtime_proof'])
        for name in ['test_c08_mine_weapon_draw_registration', 'test_all_c08_mine_weapon_draw_input_evidence_is_exact', 'test_mine_weapon_draw_state', 'test_reference_graph_and_actual_c08_mine_weapon_draw']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2955']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_mine_weapon_draw_state'))
        self.assertTrue(ledger['N2955']['deferred_exprs'])
        self.assertTrue(any('owned' in d.lower() for d in ledger['N2955']['deferred_exprs']))

    def test_all_c08_mine_weapon_draw_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_mine_weapon_draw_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/MineWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2955']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mine_weapon_draw_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mine_weapon_draw_state(', state)
        self.assertLess(state.index('static func source_mine_weapon_update_state('), state.index('static func source_mine_weapon_draw_state('))
        self.assertLess(state.index('static func source_mine_weapon_draw_state('), state.index('static func set_rotation_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mine_weapon_draw(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MineWeaponDrawProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MINE_WEAPON_DRAW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
