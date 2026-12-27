import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RepairBeamWeaponShootProof.gd'

PROOF_KEYS = ['all_null_noop', 'values_ignored', 'ops_always_empty', 'no_thrown_ever', 'repeated_calls_identical', 'extreme_floats_noop', 'mount_target_untouched', 'rotation_ignored']

EXPECTED_EXPRS = ['        //does nothing, shooting is handled in update()']

INPUT_SYMBOLS = ['source_repair_beam_weapon_shoot_state_input.unit', 'source_repair_beam_weapon_shoot_state_input.mount', 'source_repair_beam_weapon_shoot_state_input.shoot_x', 'source_repair_beam_weapon_shoot_state_input.shoot_y', 'source_repair_beam_weapon_shoot_state_input.rotation', 'source_repair_beam_weapon_shoot_state_result.ops', 'source_repair_beam_weapon_shoot_state_result.result', 'source_repair_beam_weapon_shoot_state_result.thrown_error', 'source_repair_beam_weapon_shoot_state_result.thrown_stage']


class C08RepairBeamWeaponShootTests(unittest.TestCase):
    def test_c08_repair_beam_weapon_shoot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RepairBeamWeapon.shoot(Unit,WeaponMount,float,float,float)', ledger['N2919']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2919']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_repair_beam_weapon_shoot_state', ledger['N2919']['godot_owner'])
        self.assertIn('/root/C08RepairBeamWeaponShootProof', ledger['N2919']['runtime_proof'])
        for name in ['test_c08_repair_beam_weapon_shoot_registration', 'test_all_c08_repair_beam_weapon_shoot_input_evidence_is_exact', 'test_repair_beam_weapon_shoot_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_shoot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2919']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_shoot_state'))
        self.assertTrue(ledger['N2919']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2919']['deferred_exprs']))

    def test_all_c08_repair_beam_weapon_shoot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_shoot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/RepairBeamWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2919']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_repair_beam_weapon_shoot_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_repair_beam_weapon_shoot_state(', state)
        self.assertLess(state.index('static func source_repair_beam_weapon_check_target_state('), state.index('static func source_repair_beam_weapon_shoot_state('))
        self.assertLess(state.index('static func source_repair_beam_weapon_shoot_state('), state.index('static func source_repair_beam_weapon_init_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_repair_beam_weapon_shoot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RepairBeamWeaponShootProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_REPAIR_BEAM_WEAPON_SHOOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
