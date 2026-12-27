import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponFindTargetProof.gd'

PROOF_KEYS = ['effective_range_adds_abs_negative_shoot_y', 'shoot_y_positive_same_effective_range', 'unit_null_npe_before_callee', 'ground_false_tile_predicate_no_reads', 'target_under_blocks_short_circuits_block', 'under_bullets_blocks_tile_predicate', 'predicates_forward_and_result_verbatim', 'tile_predicate_null_reads_throw']

EXPECTED_EXPRS = ['    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));']

INPUT_SYMBOLS = ['source_weapon_find_target_state_input.unit_null', 'source_weapon_find_target_state_input.unit_team', 'source_weapon_find_target_state_input.x', 'source_weapon_find_target_state_input.y', 'source_weapon_find_target_state_input.target_range', 'source_weapon_find_target_state_input.shoot_y', 'source_weapon_find_target_state_input.air', 'source_weapon_find_target_state_input.ground', 'source_weapon_find_target_state_input.target_under_blocks', 'source_weapon_find_target_state_input.candidate_block_under_bullets', 'source_weapon_find_target_state_input.candidate_unit_check_target', 'source_weapon_find_target_state_input.closest_target_result', 'source_weapon_find_target_state_result.ops', 'source_weapon_find_target_state_result.effective_range', 'source_weapon_find_target_state_result.unit_predicate_air', 'source_weapon_find_target_state_result.unit_predicate_ground', 'source_weapon_find_target_state_result.candidate_unit_predicate_result', 'source_weapon_find_target_state_result.tile_predicate_result', 'source_weapon_find_target_state_result.tile_type_read', 'source_weapon_find_target_state_result.tile_block_read', 'source_weapon_find_target_state_result.result', 'source_weapon_find_target_state_result.thrown_error', 'source_weapon_find_target_state_result.thrown_stage']


class C08WeaponFindTargetTests(unittest.TestCase):
    def test_c08_weapon_find_target_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.findTarget(Unit,float,float,float,boolean,boolean)', ledger['N2916']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2916']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_find_target_state', ledger['N2916']['godot_owner'])
        self.assertIn('/root/C08WeaponFindTargetProof', ledger['N2916']['runtime_proof'])
        for name in ['test_c08_weapon_find_target_registration', 'test_all_c08_weapon_find_target_input_evidence_is_exact', 'test_weapon_find_target_state', 'test_reference_graph_and_actual_c08_weapon_find_target']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2916']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_find_target_state'))
        self.assertTrue(ledger['N2916']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2916']['deferred_exprs']))

    def test_all_c08_weapon_find_target_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_find_target_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2916']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_find_target_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_find_target_state(', state)
        self.assertLess(state.index('static func source_weapon_update_aim_state('), state.index('static func source_weapon_find_target_state('))
        self.assertLess(state.index('static func source_weapon_find_target_state('), state.index('static func source_weapon_check_target_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_find_target(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponFindTargetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_FIND_TARGET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
