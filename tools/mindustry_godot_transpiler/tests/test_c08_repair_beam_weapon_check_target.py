import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RepairBeamWeaponCheckTargetProof.gd'

PROOF_KEYS = ['valid_same_team_damaged', 'range_widened_half_hit_size', 'enemy_team_invalid', 'undamaged_invalid', 'not_healthc_short_circuits', 'within_false_short_circuits', 'unit_null_hit_size_before_within', 'target_null_within_throws']

EXPECTED_EXPRS = ['        return !(target.within(unit, range + unit.hitSize/2f) && target.team() == unit.team && target instanceof Healthc u && u.damaged() && u.isValid());']

INPUT_SYMBOLS = ['source_repair_beam_weapon_check_target_state_input.unit_null', 'source_repair_beam_weapon_check_target_state_input.unit_team', 'source_repair_beam_weapon_check_target_state_input.unit_hit_size', 'source_repair_beam_weapon_check_target_state_input.target', 'source_repair_beam_weapon_check_target_state_input.x', 'source_repair_beam_weapon_check_target_state_input.y', 'source_repair_beam_weapon_check_target_state_input.target_range', 'source_repair_beam_weapon_check_target_state_result.ops', 'source_repair_beam_weapon_check_target_state_result.eff_range', 'source_repair_beam_weapon_check_target_state_result.within_result', 'source_repair_beam_weapon_check_target_state_result.team_read', 'source_repair_beam_weapon_check_target_state_result.healthc_read', 'source_repair_beam_weapon_check_target_state_result.damaged_read', 'source_repair_beam_weapon_check_target_state_result.is_valid_read', 'source_repair_beam_weapon_check_target_state_result.valid', 'source_repair_beam_weapon_check_target_state_result.result', 'source_repair_beam_weapon_check_target_state_result.thrown_error', 'source_repair_beam_weapon_check_target_state_result.thrown_stage']


class C08RepairBeamWeaponCheckTargetTests(unittest.TestCase):
    def test_c08_repair_beam_weapon_check_target_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RepairBeamWeapon.checkTarget(Unit,Teamc,float,float,float)', ledger['N2919']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2919']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_repair_beam_weapon_check_target_state', ledger['N2919']['godot_owner'])
        self.assertIn('/root/C08RepairBeamWeaponCheckTargetProof', ledger['N2919']['runtime_proof'])
        for name in ['test_c08_repair_beam_weapon_check_target_registration', 'test_all_c08_repair_beam_weapon_check_target_input_evidence_is_exact', 'test_repair_beam_weapon_check_target_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_check_target']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2919']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_check_target_state'))
        self.assertTrue(ledger['N2919']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2919']['deferred_exprs']))

    def test_all_c08_repair_beam_weapon_check_target_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_check_target_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/RepairBeamWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2919']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_repair_beam_weapon_check_target_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_repair_beam_weapon_check_target_state(', state)
        self.assertLess(state.index('static func source_repair_beam_weapon_find_target_state('), state.index('static func source_repair_beam_weapon_check_target_state('))
        self.assertLess(state.index('static func source_repair_beam_weapon_check_target_state('), state.index('static func source_repair_beam_weapon_shoot_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_repair_beam_weapon_check_target(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RepairBeamWeaponCheckTargetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_REPAIR_BEAM_WEAPON_CHECK_TARGET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
