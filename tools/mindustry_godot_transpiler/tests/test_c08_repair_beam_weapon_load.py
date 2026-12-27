import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RepairBeamWeaponLoadProof.gd'

PROOF_KEYS = ['super_first_then_fixed_names', 'sequential_assignment', 'super_throw_skips_finds', 'find_throw_keeps_prior_regions', 'find_null_result_assigned', 'fixed_names_not_weapon_name', 'later_fields_keep_old_on_throw', 'all_four_fields_replaced']

EXPECTED_EXPRS = ['        laser = Core.atlas.find("laser-white");', '        laserEnd = Core.atlas.find("laser-white-end");', '        laserTop = Core.atlas.find("laser-top");', '        laserTopEnd = Core.atlas.find("laser-top-end");']

INPUT_SYMBOLS = ['source_repair_beam_weapon_load_state_input.super_throws', 'source_repair_beam_weapon_load_state_input.atlas_find_results', 'source_repair_beam_weapon_load_state_input.atlas_find_throw_index', 'source_repair_beam_weapon_load_state_input.current_laser', 'source_repair_beam_weapon_load_state_input.current_laser_end', 'source_repair_beam_weapon_load_state_input.current_laser_top', 'source_repair_beam_weapon_load_state_input.current_laser_top_end', 'source_repair_beam_weapon_load_state_result.ops', 'source_repair_beam_weapon_load_state_result.laser', 'source_repair_beam_weapon_load_state_result.laser_end', 'source_repair_beam_weapon_load_state_result.laser_top', 'source_repair_beam_weapon_load_state_result.laser_top_end', 'source_repair_beam_weapon_load_state_result.thrown_error', 'source_repair_beam_weapon_load_state_result.thrown_stage', 'source_repair_beam_weapon_load_state_result.thrown_index']


class C08RepairBeamWeaponLoadTests(unittest.TestCase):
    def test_c08_repair_beam_weapon_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RepairBeamWeapon.load()', ledger['N2919']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2919']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_repair_beam_weapon_load_state', ledger['N2919']['godot_owner'])
        self.assertIn('/root/C08RepairBeamWeaponLoadProof', ledger['N2919']['runtime_proof'])
        for name in ['test_c08_repair_beam_weapon_load_registration', 'test_all_c08_repair_beam_weapon_load_input_evidence_is_exact', 'test_repair_beam_weapon_load_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2919']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_load_state'))
        self.assertTrue(ledger['N2919']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2919']['deferred_exprs']))

    def test_all_c08_repair_beam_weapon_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/RepairBeamWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2919']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_repair_beam_weapon_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_repair_beam_weapon_load_state(', state)
        self.assertLess(state.index('static func source_repair_beam_weapon_add_stats_state('), state.index('static func source_repair_beam_weapon_load_state('))
        self.assertLess(state.index('static func source_repair_beam_weapon_load_state('), state.index('static func source_repair_beam_weapon_find_target_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_repair_beam_weapon_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RepairBeamWeaponLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_REPAIR_BEAM_WEAPON_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
