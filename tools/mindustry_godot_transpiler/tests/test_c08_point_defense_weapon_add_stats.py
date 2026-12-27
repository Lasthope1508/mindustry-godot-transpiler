import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PointDefenseWeaponAddStatsProof.gd'

PROOF_KEYS = ['add_then_super_order', 'no_row_before_add', 'bundle_text_verbatim', 'null_bundle_text_added', 'table_null_throws_before_super', 'add_throw_skips_super', 'super_throw_after_add', 'unit_type_forwarded_to_super']

EXPECTED_EXPRS = ['        t.add(Core.bundle.format("weapon.pointdefense"));', '        super.addStats(u, t);']

INPUT_SYMBOLS = ['source_point_defense_weapon_add_stats_state_input.unit_type', 'source_point_defense_weapon_add_stats_state_input.table_null', 'source_point_defense_weapon_add_stats_state_input.bundle_format_result', 'source_point_defense_weapon_add_stats_state_input.add_throws', 'source_point_defense_weapon_add_stats_state_input.super_throws', 'source_point_defense_weapon_add_stats_state_result.ops', 'source_point_defense_weapon_add_stats_state_result.added_text', 'source_point_defense_weapon_add_stats_state_result.super_called', 'source_point_defense_weapon_add_stats_state_result.thrown_error', 'source_point_defense_weapon_add_stats_state_result.thrown_stage']


class C08PointDefenseWeaponAddStatsTests(unittest.TestCase):
    def test_c08_point_defense_weapon_add_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PointDefenseWeapon.addStats(UnitType,Table)', ledger['N2918']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2918']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_point_defense_weapon_add_stats_state', ledger['N2918']['godot_owner'])
        self.assertIn('/root/C08PointDefenseWeaponAddStatsProof', ledger['N2918']['runtime_proof'])
        for name in ['test_c08_point_defense_weapon_add_stats_registration', 'test_all_c08_point_defense_weapon_add_stats_input_evidence_is_exact', 'test_point_defense_weapon_add_stats_state', 'test_reference_graph_and_actual_c08_point_defense_weapon_add_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2918']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_weapon_add_stats_state'))
        self.assertTrue(ledger['N2918']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2918']['deferred_exprs']))

    def test_all_c08_point_defense_weapon_add_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_point_defense_weapon_add_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/weapons/PointDefenseWeapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2918']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_point_defense_weapon_add_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_point_defense_weapon_add_stats_state(', state)
        self.assertLess(state.index('static func source_point_defense_bullet_weapon_handle_bullet_state('), state.index('static func source_point_defense_weapon_add_stats_state('))
        self.assertLess(state.index('static func source_point_defense_weapon_add_stats_state('), state.index('static func source_point_defense_weapon_find_target_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_point_defense_weapon_add_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PointDefenseWeaponAddStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_POINT_DEFENSE_WEAPON_ADD_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
