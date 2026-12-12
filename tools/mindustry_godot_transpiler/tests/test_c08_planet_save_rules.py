import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetSaveRulesProof.gd'

PROOF_KEYS = ['planet_save_rules_key', 'planet_save_rules_op', 'planet_save_rules_identity', 'planet_save_rules_empty_name', 'planet_save_rules_op_shape', 'planet_save_rules_suffix', 'planet_save_rules_empty_rules', 'planet_save_rules_single_op']

EXPECTED_EXPRS = ['    public void saveRules(){', '        Core.settings.putJson(name + "-campaign-rules", campaignRules);']

INPUT_SYMBOLS = ['source_planet_save_rules_input.planet_name', 'source_planet_save_rules_input.campaign_rules', 'source_planet_save_rules_result.settings_ops']


class C08PlanetSaveRulesTests(unittest.TestCase):
    def test_c08_planet_save_rules_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.saveRules()', ledger['N2736']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2736']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_save_rules_state', ledger['N2736']['godot_owner'])
        self.assertIn('/root/C08PlanetSaveRulesProof', ledger['N2736']['runtime_proof'])
        for name in ['test_c08_planet_save_rules_registration', 'test_all_c08_planet_save_rules_input_evidence_is_exact', 'test_planet_save_rules_state', 'test_reference_graph_and_actual_c08_planet_save_rules']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2736']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_save_rules_state'))
        self.assertTrue(ledger['N2736']['deferred_exprs'])

    def test_all_c08_planet_save_rules_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_save_rules_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2736']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_save_rules_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_save_rules_state('), state_text.index('static func source_planet_get_start_sector_state('))
        self.assertIn('static func source_planet_save_rules_state(planet_name: String, campaign_rules: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_save_rules(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetSaveRulesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_SAVE_RULES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
