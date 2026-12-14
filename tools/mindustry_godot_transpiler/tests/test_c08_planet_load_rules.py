import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetLoadRulesProof.gd'

PROOF_KEYS = ['planet_load_rules_key_built', 'planet_load_rules_loaded_identity', 'planet_load_rules_ops_single', 'planet_load_rules_supplier_default', 'planet_load_rules_name_verbatim', 'planet_load_rules_empty_loaded', 'planet_load_rules_current_not_mutated', 'planet_load_rules_result_keys']

EXPECTED_EXPRS = ['    public void loadRules(){', '        campaignRules = Core.settings.getJson(name + "-campaign-rules", CampaignRules.class, () -> campaignRules);']

INPUT_SYMBOLS = ['source_planet_load_rules_state_input.planet_name', 'source_planet_load_rules_state_input.campaign_rules', 'source_planet_load_rules_state_input.loaded_rules', 'source_planet_load_rules_state_result.campaign_rules', 'source_planet_load_rules_state_result.ops']


class C08PlanetLoadRulesTests(unittest.TestCase):
    def test_c08_planet_load_rules_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.loadRules()', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_load_rules_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08PlanetLoadRulesProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_planet_load_rules_registration', 'test_all_c08_planet_load_rules_input_evidence_is_exact', 'test_planet_load_rules_state', 'test_reference_graph_and_actual_c08_planet_load_rules']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_load_rules_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_planet_load_rules_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_load_rules_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_load_rules_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_load_rules_state(planet_name: String, campaign_rules: Dictionary, loaded_rules: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_planet_save_rules_state("),
            state.index("static func source_planet_load_rules_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_load_rules(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetLoadRulesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_LOAD_RULES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
