import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetLoadStatsProof.gd'

PROOF_KEYS = ['planet_load_stats_null_parent_loads', 'planet_load_stats_key_built', 'planet_load_stats_ops_single', 'planet_load_stats_parent_no_ops', 'planet_load_stats_parent_keeps_current', 'planet_load_stats_fresh_default', 'planet_load_stats_name_verbatim', 'planet_load_stats_current_not_mutated']

EXPECTED_EXPRS = ['    public void loadStats(){', "        //there is no need to load stats if the parent's ones are used", '        if(statParent == null){', '            campaignStats = Core.settings.getJson(name + "-campaign-stats", CampaignStats.class, CampaignStats::new);']

INPUT_SYMBOLS = ['source_planet_load_stats_state_input.planet_name', 'source_planet_load_stats_state_input.stat_parent', 'source_planet_load_stats_state_input.campaign_stats', 'source_planet_load_stats_state_input.loaded_stats', 'source_planet_load_stats_state_result.campaign_stats', 'source_planet_load_stats_state_result.ops']


class C08PlanetLoadStatsTests(unittest.TestCase):
    def test_c08_planet_load_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.loadStats()', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_load_stats_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08PlanetLoadStatsProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_planet_load_stats_registration', 'test_all_c08_planet_load_stats_input_evidence_is_exact', 'test_planet_load_stats_state', 'test_reference_graph_and_actual_c08_planet_load_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_load_stats_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_planet_load_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_load_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_load_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_load_stats_state(planet_name: String, stat_parent: Variant, campaign_stats: Dictionary, loaded_stats: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_planet_load_rules_state("),
            state.index("static func source_planet_load_stats_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_load_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetLoadStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_LOAD_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
