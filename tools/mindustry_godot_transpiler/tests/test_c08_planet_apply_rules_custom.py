import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetApplyRulesCustomProof.gd'

PROOF_KEYS = ['planet_apply_rules_custom_attributes_cleared', 'planet_apply_rules_custom_env', 'planet_apply_rules_custom_planet', 'planet_apply_rules_custom_campaign_applied', 'planet_apply_rules_custom_campaign_skipped', 'planet_apply_rules_custom_fog_from_campaign', 'planet_apply_rules_custom_setter_fields_kept', 'planet_apply_rules_custom_input_untouched']

EXPECTED_EXPRS = ['    public void applyRules(Rules rules, boolean customGame){', '        ruleSetter.get(rules);', '        rules.attributes.clear();', '        rules.attributes.add(defaultAttributes);', '        rules.env = defaultEnv;', '        rules.planet = this;', '        if(!customGame){', '            campaignRules.apply(this, rules);']

INPUT_SYMBOLS = ['source_planet_apply_rules_custom_input.rules', 'source_planet_apply_rules_custom_input.custom_game', 'source_planet_apply_rules_custom_input.default_attributes', 'source_planet_apply_rules_custom_input.default_env', 'source_planet_apply_rules_custom_input.planet', 'source_planet_apply_rules_custom_input.campaign', 'source_planet_apply_rules_custom_input.wave_team_rules', 'source_planet_apply_rules_custom_input.planet_show_rts_ai_rule', 'source_planet_apply_rules_custom_input.is_game', 'source_planet_apply_rules_custom_input.units', 'source_planet_apply_rules_custom_result.rules', 'source_planet_apply_rules_custom_result.wave_team_rules', 'source_planet_apply_rules_custom_result.campaign_applied']


class C08PlanetApplyRulesCustomTests(unittest.TestCase):
    def test_c08_planet_apply_rules_custom_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.applyRules(Rules, boolean)', ledger['N2724']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2724']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_apply_rules_custom_state', ledger['N2724']['godot_owner'])
        self.assertIn('/root/C08PlanetApplyRulesCustomProof', ledger['N2724']['runtime_proof'])
        for name in ['test_c08_planet_apply_rules_custom_registration', 'test_all_c08_planet_apply_rules_custom_input_evidence_is_exact', 'test_planet_apply_rules_custom_state', 'test_reference_graph_and_actual_c08_planet_apply_rules_custom']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2724']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_apply_rules_custom_state'))
        self.assertTrue(ledger['N2724']['deferred_exprs'])

    def test_all_c08_planet_apply_rules_custom_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_apply_rules_custom_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2724']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_apply_rules_custom_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_apply_rules_state('), state_text.index('static func source_planet_apply_rules_custom_state('))
        self.assertLess(state_text.index('static func source_planet_apply_rules_custom_state('), state_text.index('static func source_planet_preset_state('))
        self.assertIn('static func source_planet_apply_rules_custom_state(rules: Dictionary, custom_game: bool, default_attributes: Dictionary, default_env: int, planet: Variant, campaign: Dictionary, wave_team_rules: Dictionary, planet_show_rts_ai_rule: bool, is_game: bool, units: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_apply_rules_custom(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetApplyRulesCustomProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_APPLY_RULES_CUSTOM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
