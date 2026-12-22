import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRulesRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RulesUnitCrashDamageProof.gd'

PROOF_KEYS = ['defaults_one', 'global_crash_multiplier', 'team_crash_multiplier', 'unit_damage_leg', 'float32_left_to_right', 'zero_multiplier', 'negative_multiplier', 'missing_team_defaults']

EXPECTED_EXPRS = ['    public float unitCrashDamage(Team team){', '        return unitDamage(team) * unitCrashDamageMultiplier * teams.get(team).unitCrashDamageMultiplier;']

INPUT_SYMBOLS = ['source_rules_unit_crash_damage_state_input.rules_state', 'source_rules_unit_crash_damage_state_input.team_id', 'source_rules_unit_crash_damage_state_result.unit_crash_damage', 'source_rules_unit_crash_damage_state_result.unit_damage']


class C08RulesUnitCrashDamageTests(unittest.TestCase):
    def test_c08_rules_unit_crash_damage_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Rules.unitCrashDamage(Team)', ledger['N2884']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2884']['source_symbols'])
        self.assertIn('SourceRulesRuntimeState.source_rules_unit_crash_damage_state', ledger['N2884']['godot_owner'])
        self.assertIn('/root/C08RulesUnitCrashDamageProof', ledger['N2884']['runtime_proof'])
        for name in ['test_c08_rules_unit_crash_damage_registration', 'test_all_c08_rules_unit_crash_damage_input_evidence_is_exact', 'test_rules_unit_crash_damage_state', 'test_reference_graph_and_actual_c08_rules_unit_crash_damage']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2884']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRulesRuntimeState.source_rules_unit_crash_damage_state'))
        self.assertTrue(ledger['N2884']['deferred_exprs'])

    def test_all_c08_rules_unit_crash_damage_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_rules_unit_crash_damage_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Rules.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2884']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_rules_unit_crash_damage_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_rules_unit_crash_damage_state(', state)
        self.assertLess(state.index('static func source_rules_unit_health_state('), state.index('static func source_rules_unit_crash_damage_state('))
        self.assertLess(state.index('static func source_rules_unit_crash_damage_state('), state.index('static func source_rules_unit_mine_speed_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_rules_unit_crash_damage(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RulesUnitCrashDamageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RULES_UNIT_CRASH_DAMAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
