import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoUpdateStatsProof.gd'

PROOF_KEYS = ['update_stats_full_window_mean', 'update_stats_unloaded_fills_then_adds', 'update_stats_negative_counter_clamped', 'update_stats_partial_window_raw_mean', 'update_stats_last_wraps', 'update_stats_fill_preserves_last', 'update_stats_nan_counter', 'update_stats_empty_two_keys']

EXPECTED_EXPRS = ['    void updateStats(ObjectMap<Item, ExportStat> map){', '        map.each((item, stat) -> {', '            if(!stat.loaded){', '                stat.means.fill(stat.mean);', '                stat.loaded = true;', '            stat.means.add(Math.max(stat.counter, 0));', '            stat.counter = 0;', '            stat.mean = stat.means.rawMean();', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_update_stats_input.stats', 'source_sector_info_update_stats_result.stats', 'source_sector_info_update_stats_result.throws']


class C08SectorInfoUpdateStatsTests(unittest.TestCase):
    def test_c08_sector_info_update_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.updateStats(ObjectMap<Item, ExportStat>)', ledger['N2716']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2716']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_update_stats_state', ledger['N2716']['godot_owner'])
        self.assertIn('/root/C08SectorInfoUpdateStatsProof', ledger['N2716']['runtime_proof'])
        for name in ['test_c08_sector_info_update_stats_registration', 'test_all_c08_sector_info_update_stats_input_evidence_is_exact', 'test_sector_info_update_stats_state', 'test_reference_graph_and_actual_c08_sector_info_update_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2716']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_update_stats_state'))
        self.assertTrue(ledger['N2716']['deferred_exprs'])

    def test_all_c08_sector_info_update_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_update_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2716']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_update_stats_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_get_import_rate_state('), state_text.index('static func source_sector_info_update_stats_state('))
        self.assertLess(state_text.index('static func source_sector_info_update_stats_state('), state_text.index('static func source_sector_info_export_rates_state('))
        self.assertIn('static func source_sector_info_update_stats_state(stats: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_update_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoUpdateStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_UPDATE_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
