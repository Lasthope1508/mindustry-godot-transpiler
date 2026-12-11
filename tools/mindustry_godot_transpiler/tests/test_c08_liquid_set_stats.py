import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidSetStatsProof.gd'

PROOF_KEYS = ['liquid_set_stats_basic_rows', 'liquid_set_stats_zero_values_still_listed', 'liquid_set_stats_raw_percent_value', 'liquid_set_stats_negative_temperature_kept', 'liquid_set_stats_row_count', 'liquid_set_stats_order', 'liquid_set_stats_kinds_percent', 'liquid_set_stats_values_float']

EXPECTED_EXPRS = ['    public void setStats(){', '        stats.addPercent(Stat.explosiveness, explosiveness);', '        stats.addPercent(Stat.flammability, flammability);', '        stats.addPercent(Stat.temperature, temperature);', '        stats.addPercent(Stat.heatCapacity, heatCapacity);', '        stats.addPercent(Stat.viscosity, viscosity);', 'public class Liquid extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_liquid_set_stats_input.explosiveness', 'source_liquid_set_stats_input.flammability', 'source_liquid_set_stats_input.temperature', 'source_liquid_set_stats_input.heat_capacity', 'source_liquid_set_stats_input.viscosity', 'source_liquid_set_stats_result.stats']


class C08LiquidSetStatsTests(unittest.TestCase):
    def test_c08_liquid_set_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Liquid.setStats()', ledger['N2686']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2686']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_liquid_set_stats_state', ledger['N2686']['godot_owner'])
        self.assertIn('/root/C08LiquidSetStatsProof', ledger['N2686']['runtime_proof'])
        for name in ['test_c08_liquid_set_stats_registration', 'test_all_c08_liquid_set_stats_input_evidence_is_exact', 'test_liquid_set_stats_state', 'test_reference_graph_and_actual_c08_liquid_set_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2686']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_set_stats_state'))
        self.assertTrue(ledger['N2686']['deferred_exprs'])

    def test_all_c08_liquid_set_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_set_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2686']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_set_stats_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_set_stats_state('), state_text.index('static func source_liquid_set_stats_state('))
        self.assertLess(state_text.index('static func source_liquid_set_stats_state('), state_text.index('static func source_status_effect_set_stats_state('))
        self.assertIn('static func source_liquid_set_stats_state(explosiveness: float, flammability: float, temperature: float, heat_capacity: float, viscosity: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_set_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidSetStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_SET_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
