import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GamemodeApplyProof.gd'

PROOF_KEYS = ['gamemode_survival_preset', 'gamemode_sandbox_preset', 'gamemode_attack_preset_wave_spacing', 'gamemode_attack_wave_team_infinite', 'gamemode_pvp_preset', 'gamemode_editor_preset', 'gamemode_untouched_fields_preserved', 'gamemode_identity_return']

EXPECTED_EXPRS = ['public enum Gamemode{', '    survival(rules -> {', '        rules.waveTimer = true;', '        rules.waves = true;', '    sandbox(rules -> {', '        rules.infiniteResources = true;', '        rules.allowEditRules = true;', '        rules.waveTimer = false;', '    attack(rules -> {', '        rules.attackMode = true;', '        rules.waveSpacing = 2f * Time.toMinutes;', '        rules.waveTeam.rules().infiniteResources = true;', '    pvp(rules -> {', '        rules.pvp = true;', '        rules.enemyCoreBuildRadius = 600f;', '        rules.buildCostMultiplier = 1f;', '        rules.buildSpeedMultiplier = 1f;', '        rules.unitBuildSpeedMultiplier = 2f;', '    editor(true, rules -> {', '        rules.instantBuild = true;', '        rules.editor = true;', '        rules.waves = false;', '    public Rules apply(Rules in){', '        rules.get(in);', '        return in;']

INPUT_SYMBOLS = ['source_gamemode_apply_input.mode_name', 'source_gamemode_apply_input.rules', 'source_gamemode_apply_input.wave_team_rules', 'source_gamemode_apply_result.rules', 'source_gamemode_apply_result.wave_team_rules']


class C08GamemodeApplyTests(unittest.TestCase):
    def test_c08_gamemode_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Gamemode.apply(Rules)', ledger['N2697']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2697']['source_symbols'])
        self.assertIn('SourceGameState.source_gamemode_apply_state', ledger['N2697']['godot_owner'])
        self.assertIn('/root/C08GamemodeApplyProof', ledger['N2697']['runtime_proof'])
        for name in ['test_c08_gamemode_apply_registration', 'test_all_c08_gamemode_apply_input_evidence_is_exact', 'test_gamemode_apply_state', 'test_reference_graph_and_actual_c08_gamemode_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2697']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_gamemode_apply_state'))
        self.assertTrue(ledger['N2697']['deferred_exprs'])

    def test_all_c08_gamemode_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_gamemode_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Gamemode.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2697']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_gamemode_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_gamemode_apply_state('), state_text.index('static func source_gamemode_valid_state('))
        self.assertIn('static func source_gamemode_apply_state(mode_name: String, rules: Dictionary, wave_team_rules: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_gamemode_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GamemodeApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAMEMODE_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
