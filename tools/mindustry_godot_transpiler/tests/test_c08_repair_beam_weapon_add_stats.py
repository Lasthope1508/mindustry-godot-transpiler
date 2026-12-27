import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RepairBeamWeaponAddStatsProof.gd'

PROOF_KEYS = ['row_then_add_no_super', 'default_repair_speed_18', 'mirror_2x_prefix', 'negative_truncates_toward_zero', 'unit_type_ignored_null', 'table_null_row_throws', 'add_throw_after_row', 'localized_null_stringifies']

EXPECTED_EXPRS = ['        w.row();', '        w.add("[lightgray]" + Stat.repairSpeed.localized() + ": " + (mirror ? "2x " : "") + "[white]" + (int)(repairSpeed * 60) + " " + StatUnit.perSecond.localized());']

INPUT_SYMBOLS = ['source_repair_beam_weapon_add_stats_state_input.unit_type', 'source_repair_beam_weapon_add_stats_state_input.table_null', 'source_repair_beam_weapon_add_stats_state_input.mirror', 'source_repair_beam_weapon_add_stats_state_input.repair_speed', 'source_repair_beam_weapon_add_stats_state_input.stat_repair_speed_localized', 'source_repair_beam_weapon_add_stats_state_input.stat_per_second_localized', 'source_repair_beam_weapon_add_stats_state_input.add_throws', 'source_repair_beam_weapon_add_stats_state_result.ops', 'source_repair_beam_weapon_add_stats_state_result.added_text', 'source_repair_beam_weapon_add_stats_state_result.repair_speed_int', 'source_repair_beam_weapon_add_stats_state_result.super_called', 'source_repair_beam_weapon_add_stats_state_result.thrown_error', 'source_repair_beam_weapon_add_stats_state_result.thrown_stage']


class C08RepairBeamWeaponAddStatsTests(unittest.TestCase):
    def test_c08_repair_beam_weapon_add_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('RepairBeamWeapon.addStats(UnitType,Table)', ledger['N2919']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2919']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_repair_beam_weapon_add_stats_state', ledger['N2919']['godot_owner'])
        self.assertIn('/root/C08RepairBeamWeaponAddStatsProof', ledger['N2919']['runtime_proof'])
        for name in ['test_c08_repair_beam_weapon_add_stats_registration', 'test_all_c08_repair_beam_weapon_add_stats_input_evidence_is_exact', 'test_repair_beam_weapon_add_stats_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_add_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2919']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_add_stats_state'))
        self.assertTrue(ledger['N2919']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2919']['deferred_exprs']))

    def test_all_c08_repair_beam_weapon_add_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_repair_beam_weapon_add_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/RepairBeamWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2919']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_repair_beam_weapon_add_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_repair_beam_weapon_add_stats_state(', state)
        self.assertLess(state.index('static func source_point_defense_weapon_check_target_state('), state.index('static func source_repair_beam_weapon_add_stats_state('))
        self.assertLess(state.index('static func source_repair_beam_weapon_add_stats_state('), state.index('static func source_repair_beam_weapon_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_repair_beam_weapon_add_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RepairBeamWeaponAddStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_REPAIR_BEAM_WEAPON_ADD_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
