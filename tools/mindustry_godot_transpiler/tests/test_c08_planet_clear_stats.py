import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetClearStatsProof.gd'

PROOF_KEYS = ['planet_clear_stats_parent_op', 'planet_clear_stats_parent_identity', 'planet_clear_stats_null_fresh', 'planet_clear_stats_null_key', 'planet_clear_stats_null_value_identity', 'planet_clear_stats_self_fresh', 'planet_clear_stats_empty_name', 'planet_clear_stats_single_op']

EXPECTED_EXPRS = ['    public void clearStats(){', '        if(statParent != null && statParent != this){', '            statParent.clearStats();', '            campaignStats = new CampaignStats();', '            saveStats();']

INPUT_SYMBOLS = ['source_planet_clear_stats_input.planet_name', 'source_planet_clear_stats_input.stat_parent', 'source_planet_clear_stats_input.campaign_stats', 'source_planet_clear_stats_result.settings_ops', 'source_planet_clear_stats_result.campaign_stats']


class C08PlanetClearStatsTests(unittest.TestCase):
    def test_c08_planet_clear_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.clearStats()', ledger['N2746']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2746']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_clear_stats_state', ledger['N2746']['godot_owner'])
        self.assertIn('/root/C08PlanetClearStatsProof', ledger['N2746']['runtime_proof'])
        for name in ['test_c08_planet_clear_stats_registration', 'test_all_c08_planet_clear_stats_input_evidence_is_exact', 'test_planet_clear_stats_state', 'test_reference_graph_and_actual_c08_planet_clear_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2746']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_clear_stats_state'))
        self.assertTrue(ledger['N2746']['deferred_exprs'])

    def test_all_c08_planet_clear_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_clear_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2746']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_clear_stats_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_save_stats_state('), state_text.index('static func source_planet_clear_stats_state('))
        self.assertLess(state_text.index('static func source_planet_clear_stats_state('), state_text.index('static func source_planet_get_start_sector_state('))
        self.assertIn('static func source_planet_clear_stats_state(planet_name: String, stat_parent: Variant, campaign_stats: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_clear_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetClearStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_CLEAR_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
