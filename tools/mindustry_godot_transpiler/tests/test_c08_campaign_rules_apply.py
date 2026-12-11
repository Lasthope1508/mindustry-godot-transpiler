import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CampaignRulesApplyProof.gd'

PROOF_KEYS = ['campaign_fog_static_fog_and_flags', 'campaign_objective_timer_multiplier_hard', 'campaign_rts_swap_resets_wave_units', 'campaign_rts_no_swap_no_reset', 'campaign_rts_disabled_by_attack_mode', 'campaign_rts_skipped_without_planet_rule', 'campaign_difficulty_team_multipliers_eradication', 'campaign_unapplied_fields_untouched']

EXPECTED_EXPRS = ['public class CampaignRules{', '    public void apply(Planet planet, Rules rules){', '        rules.staticFog = rules.fog = fog;', '        rules.hideSpawns = hideSpawns;', '        rules.randomWaveAI = randomWaveAI;', '        rules.pauseDisabled = pauseDisabled;', '        rules.objectiveTimerMultiplier = difficulty.waveTimeMultiplier;', '        if(planet.showRtsAIRule){', '            boolean enabled = rtsAI && rules.attackMode;', '            boolean swapped = rules.teams.get(rules.waveTeam).rtsAi != enabled;', '            rules.teams.get(rules.waveTeam).rtsAi = enabled;', '            rules.teams.get(rules.waveTeam).rtsMaxSquad = 15;', '            if(swapped && Vars.state.isGame()){', '                    if(u.team == rules.waveTeam && !u.isPlayer()){', '                        u.resetController();', '        rules.teams.get(rules.waveTeam).blockHealthMultiplier = difficulty.enemyHealthMultiplier;', '        rules.teams.get(rules.waveTeam).unitHealthMultiplier = difficulty.enemyHealthMultiplier;', '        rules.teams.get(rules.waveTeam).unitCostMultiplier = 1f / difficulty.enemySpawnMultiplier;', '        rules.teams.get(rules.waveTeam).unitBuildSpeedMultiplier = difficulty.enemySpawnMultiplier;']

INPUT_SYMBOLS = ['source_campaign_rules_apply_input.campaign', 'source_campaign_rules_apply_input.rules', 'source_campaign_rules_apply_input.wave_team_rules', 'source_campaign_rules_apply_input.planet_show_rts_ai_rule', 'source_campaign_rules_apply_input.is_game', 'source_campaign_rules_apply_input.units', 'source_campaign_rules_apply_result.rules', 'source_campaign_rules_apply_result.wave_team_rules', 'source_campaign_rules_apply_result.reset_unit_indexes']


class C08CampaignRulesApplyTests(unittest.TestCase):
    def test_c08_campaign_rules_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CampaignRules.apply(Planet, Rules)', ledger['N2697']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2697']['source_symbols'])
        self.assertIn('SourceGameState.source_campaign_rules_apply_state', ledger['N2697']['godot_owner'])
        self.assertIn('/root/C08CampaignRulesApplyProof', ledger['N2697']['runtime_proof'])
        for name in ['test_c08_campaign_rules_apply_registration', 'test_all_c08_campaign_rules_apply_input_evidence_is_exact', 'test_campaign_rules_apply_state', 'test_reference_graph_and_actual_c08_campaign_rules_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2697']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_campaign_rules_apply_state'))
        self.assertTrue(ledger['N2697']['deferred_exprs'])

    def test_all_c08_campaign_rules_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_campaign_rules_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/CampaignRules.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2697']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_campaign_rules_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_campaign_rules_apply_state('), state_text.index('static func source_difficulty_info_state('))
        self.assertIn('static func source_campaign_rules_apply_state(campaign: Dictionary, rules: Dictionary, wave_team_rules: Dictionary, planet_show_rts_ai_rule: bool, is_game: bool, units: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_campaign_rules_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CampaignRulesApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CAMPAIGN_RULES_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
