import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetStatsProof.gd'

PROOF_KEYS = ['parent_leg', 'from_parent_true', 'own_leg', 'from_parent_false', 'empty_parent_dict_is_present', 'own_identity', 'string_parent_present', 'empty_own_stats']

EXPECTED_EXPRS = ['    public CampaignStats stats(){', '        return statParent != null ? statParent.campaignStats : campaignStats;']

INPUT_SYMBOLS = ['source_planet_stats_state_input.stat_parent', 'source_planet_stats_state_input.parent_stats', 'source_planet_stats_state_input.campaign_stats', 'source_planet_stats_state_result.stats', 'source_planet_stats_state_result.from_parent']


class C08PlanetStatsTests(unittest.TestCase):
    def test_c08_planet_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.stats()', ledger['N2864']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2864']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_stats_state', ledger['N2864']['godot_owner'])
        self.assertIn('/root/C08PlanetStatsProof', ledger['N2864']['runtime_proof'])
        for name in ['test_c08_planet_stats_registration', 'test_all_c08_planet_stats_input_evidence_is_exact', 'test_planet_stats_state', 'test_reference_graph_and_actual_c08_planet_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2864']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_stats_state'))
        self.assertTrue(ledger['N2864']['deferred_exprs'])

    def test_all_c08_planet_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2864']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_stats_state(', state)
        self.assertLess(state.index('static func source_planet_load_rules_state('), state.index('static func source_planet_stats_state('))
        self.assertLess(state.index('static func source_planet_stats_state('), state.index('static func source_planet_load_stats_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
