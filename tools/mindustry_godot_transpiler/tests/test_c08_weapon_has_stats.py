import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponHasStatsProof.gd'

PROOF_KEYS = ['display_true_returns_true', 'display_false_returns_false', 'null_unit_type_still_returns_display', 'null_unit_type_display_false', 'unit_type_token_ignored', 'unit_type_ignored_flag_true', 'display_echoed', 'result_tracks_display_only']

EXPECTED_EXPRS = ['    public boolean hasStats(UnitType u){', '        return display;']

INPUT_SYMBOLS = ['source_weapon_has_stats_state_input.display', 'source_weapon_has_stats_state_input.unit_type', 'source_weapon_has_stats_state_result.has_stats', 'source_weapon_has_stats_state_result.display', 'source_weapon_has_stats_state_result.unit_type_ignored']


class C08WeaponHasStatsTests(unittest.TestCase):
    def test_c08_weapon_has_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.hasStats(UnitType)', ledger['N2916']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2916']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_has_stats_state', ledger['N2916']['godot_owner'])
        self.assertIn('/root/C08WeaponHasStatsProof', ledger['N2916']['runtime_proof'])
        for name in ['test_c08_weapon_has_stats_registration', 'test_all_c08_weapon_has_stats_input_evidence_is_exact', 'test_weapon_has_stats_state', 'test_reference_graph_and_actual_c08_weapon_has_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2916']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_has_stats_state'))
        self.assertTrue(ledger['N2916']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2916']['deferred_exprs']))

    def test_all_c08_weapon_has_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_has_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2916']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_has_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_has_stats_state(', state)
        self.assertLess(state.index('static func setup_mounts_state('), state.index('static func source_weapon_has_stats_state('))
        self.assertLess(state.index('static func source_weapon_has_stats_state('), state.index('static func source_weapon_dps_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_has_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponHasStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_HAS_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
