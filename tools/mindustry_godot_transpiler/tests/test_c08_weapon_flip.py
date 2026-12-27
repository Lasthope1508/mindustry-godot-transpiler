import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponFlipProof.gd'

PROOF_KEYS = ['negates_all_three', 'flip_sprite_toggles_both_ways', 'copy_assigned_then_flipped_original_untouched', 'negative_zero_base_rotation', 'shoot_null_assignments_done_then_throw', 'copy_throws_keeps_original_pattern', 'flip_throws_keeps_copy_assigned', 'double_flip_restores_values']

EXPECTED_EXPRS = ['    public void flip(){', '        x *= -1;', '        shootX *= -1;', '        baseRotation *= -1f;', '        flipSprite = !flipSprite;', '        shoot = shoot.copy();', '        shoot.flip();']

INPUT_SYMBOLS = ['source_weapon_flip_state_input.x', 'source_weapon_flip_state_input.shoot_x', 'source_weapon_flip_state_input.base_rotation', 'source_weapon_flip_state_input.flip_sprite', 'source_weapon_flip_state_input.shoot', 'source_weapon_flip_state_input.shoot_copy_result', 'source_weapon_flip_state_input.shoot_copy_throws', 'source_weapon_flip_state_input.shoot_flip_throws', 'source_weapon_flip_state_result.ops', 'source_weapon_flip_state_result.x', 'source_weapon_flip_state_result.shoot_x', 'source_weapon_flip_state_result.base_rotation', 'source_weapon_flip_state_result.flip_sprite', 'source_weapon_flip_state_result.shoot', 'source_weapon_flip_state_result.original_shoot_flipped', 'source_weapon_flip_state_result.thrown_error', 'source_weapon_flip_state_result.thrown_stage']


class C08WeaponFlipTests(unittest.TestCase):
    def test_c08_weapon_flip_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.flip()', ledger['N2917']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2917']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_flip_state', ledger['N2917']['godot_owner'])
        self.assertIn('/root/C08WeaponFlipProof', ledger['N2917']['runtime_proof'])
        for name in ['test_c08_weapon_flip_registration', 'test_all_c08_weapon_flip_input_evidence_is_exact', 'test_weapon_flip_state', 'test_reference_graph_and_actual_c08_weapon_flip']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2917']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_flip_state'))
        self.assertTrue(ledger['N2917']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2917']['deferred_exprs']))

    def test_all_c08_weapon_flip_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_flip_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2917']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_flip_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_flip_state(', state)
        self.assertLess(state.index('static func source_weapon_bullet_rotation_state('), state.index('static func source_weapon_flip_state('))
        self.assertLess(state.index('static func source_weapon_flip_state('), state.index('static func source_weapon_copy_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_flip(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponFlipProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_FLIP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
