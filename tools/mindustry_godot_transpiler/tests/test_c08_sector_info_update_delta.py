import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoUpdateDeltaProof.gd'

PROOF_KEYS = ['update_delta_loaded_adds', 'update_delta_unloaded_fills', 'update_delta_fresh_get_or_new', 'update_delta_negative_sample', 'update_delta_oob_throws_after_fill', 'update_delta_oob_fresh_appended', 'update_delta_other_entries_untouched', 'update_delta_empty_deltas_throws']

EXPECTED_EXPRS = ['    void updateDelta(Item item, ObjectMap<Item, ExportStat> map, int[] deltas){', '        ExportStat stat = map.get(item, ExportStat::new);', '        if(!stat.loaded){', '            stat.means.fill(stat.mean);', '            stat.loaded = true;', '        stat.means.add(deltas[item.id]);', '        stat.mean = stat.means.rawMean();', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_update_delta_input.item_id', 'source_sector_info_update_delta_input.stats', 'source_sector_info_update_delta_input.deltas', 'source_sector_info_update_delta_result.stats', 'source_sector_info_update_delta_result.throws']


class C08SectorInfoUpdateDeltaTests(unittest.TestCase):
    def test_c08_sector_info_update_delta_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[])', ledger['N2726']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2726']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_update_delta_state', ledger['N2726']['godot_owner'])
        self.assertIn('/root/C08SectorInfoUpdateDeltaProof', ledger['N2726']['runtime_proof'])
        for name in ['test_c08_sector_info_update_delta_registration', 'test_all_c08_sector_info_update_delta_input_evidence_is_exact', 'test_sector_info_update_delta_state', 'test_reference_graph_and_actual_c08_sector_info_update_delta']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2726']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_update_delta_state'))
        self.assertTrue(ledger['N2726']['deferred_exprs'])

    def test_all_c08_sector_info_update_delta_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_update_delta_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2726']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_update_delta_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_update_stats_state('), state_text.index('static func source_sector_info_update_delta_state('))
        self.assertLess(state_text.index('static func source_sector_info_update_delta_state('), state_text.index('static func source_sector_info_export_rates_state('))
        self.assertIn('static func source_sector_info_update_delta_state(item_id: int, stats: Array, deltas: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_update_delta(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoUpdateDeltaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_UPDATE_DELTA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
