import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponAddStatsProof.gd'

PROOF_KEYS = ['both_blocks_ops_order', 'inaccuracy_half_shows_zero', 'inaccuracy_zero_skips_block', 'always_continuous_skips_reload_without_bullet_read', 'bullet_null_throws_after_inaccuracy_block', 'shoot_null_throws_after_row', 'mirror_prefix_and_auto_fixed_truncate', 'ammo_always_with_null_unit']

EXPECTED_EXPRS = ['    public void addStats(UnitType u, Table t){', '        if(inaccuracy > 0){', '            t.add("[lightgray]" + Stat.inaccuracy.localized() + ": [white]" + (int)inaccuracy + " " + StatUnit.degrees.localized());', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', '        StatValues.ammo(ObjectMap.of(u, bullet)).display(t);']

INPUT_SYMBOLS = ['source_weapon_add_stats_state_input.unit_type', 'source_weapon_add_stats_state_input.table_null', 'source_weapon_add_stats_state_input.inaccuracy', 'source_weapon_add_stats_state_input.stat_inaccuracy_localized', 'source_weapon_add_stats_state_input.stat_degrees_localized', 'source_weapon_add_stats_state_input.always_continuous', 'source_weapon_add_stats_state_input.reload', 'source_weapon_add_stats_state_input.bullet', 'source_weapon_add_stats_state_input.bullet_kill_shooter', 'source_weapon_add_stats_state_input.stat_reload_localized', 'source_weapon_add_stats_state_input.mirror', 'source_weapon_add_stats_state_input.shoot', 'source_weapon_add_stats_state_input.shoot_shots', 'source_weapon_add_stats_state_input.stat_per_second_localized', 'source_weapon_add_stats_state_result.ops', 'source_weapon_add_stats_state_result.inaccuracy_block', 'source_weapon_add_stats_state_result.inaccuracy_int', 'source_weapon_add_stats_state_result.reload_block', 'source_weapon_add_stats_state_result.auto_fixed', 'source_weapon_add_stats_state_result.ammo_displayed', 'source_weapon_add_stats_state_result.thrown_error', 'source_weapon_add_stats_state_result.thrown_stage']


class C08WeaponAddStatsTests(unittest.TestCase):
    def test_c08_weapon_add_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.addStats(UnitType,Table)', ledger['N2917']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2917']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_add_stats_state', ledger['N2917']['godot_owner'])
        self.assertIn('/root/C08WeaponAddStatsProof', ledger['N2917']['runtime_proof'])
        for name in ['test_c08_weapon_add_stats_registration', 'test_all_c08_weapon_add_stats_input_evidence_is_exact', 'test_weapon_add_stats_state', 'test_reference_graph_and_actual_c08_weapon_add_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2917']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_add_stats_state'))
        self.assertTrue(ledger['N2917']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2917']['deferred_exprs']))

    def test_all_c08_weapon_add_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_add_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2917']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_add_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_add_stats_state(', state)
        self.assertLess(state.index('static func source_weapon_has_stats_state('), state.index('static func source_weapon_add_stats_state('))
        self.assertLess(state.index('static func source_weapon_add_stats_state('), state.index('static func source_weapon_dps_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_add_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponAddStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_ADD_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
