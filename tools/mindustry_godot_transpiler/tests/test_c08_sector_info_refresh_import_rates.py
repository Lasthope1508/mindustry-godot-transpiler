import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoRefreshImportRatesProof.gd'

PROOF_KEYS = ['refresh_null_cache_allocates_and_sums', 'refresh_stale_length_reallocates', 'refresh_same_length_zero_fills', 'refresh_accumulates_float32', 'refresh_skips_unvisited_sectors', 'refresh_skips_no_exports_or_destination', 'refresh_oob_item_throws_partial', 'refresh_negative_size_throws']

EXPECTED_EXPRS = ['    public void refreshImportRates(Planet planet){', '        if(importRateCache == null || importRateCache.length != content.items().size){', '            importRateCache = new float[content.items().size];', '            Arrays.fill(importRateCache, 0f);', '        eachImport(planet, sector -> sector.info.export.each((item, stat) -> {', '            importRateCache[item.id] += stat.mean;', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_refresh_import_rates_input.import_rate_cache', 'source_sector_info_refresh_import_rates_input.cache_present', 'source_sector_info_refresh_import_rates_input.items_size', 'source_sector_info_refresh_import_rates_input.sectors', 'source_sector_info_refresh_import_rates_result.import_rate_cache', 'source_sector_info_refresh_import_rates_result.throws']


class C08SectorInfoRefreshImportRatesTests(unittest.TestCase):
    def test_c08_sector_info_refresh_import_rates_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.refreshImportRates(Planet)', ledger['N2726']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2726']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_refresh_import_rates_state', ledger['N2726']['godot_owner'])
        self.assertIn('/root/C08SectorInfoRefreshImportRatesProof', ledger['N2726']['runtime_proof'])
        for name in ['test_c08_sector_info_refresh_import_rates_registration', 'test_all_c08_sector_info_refresh_import_rates_input_evidence_is_exact', 'test_sector_info_refresh_import_rates_state', 'test_reference_graph_and_actual_c08_sector_info_refresh_import_rates']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2726']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_refresh_import_rates_state'))
        self.assertTrue(ledger['N2726']['deferred_exprs'])

    def test_all_c08_sector_info_refresh_import_rates_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_refresh_import_rates_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2726']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_refresh_import_rates_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_has_export_state('), state_text.index('static func source_sector_info_refresh_import_rates_state('))
        self.assertLess(state_text.index('static func source_sector_info_refresh_import_rates_state('), state_text.index('static func source_sector_info_get_import_rates_state('))
        self.assertIn('static func source_sector_info_refresh_import_rates_state(import_rate_cache: Array, cache_present: bool, items_size: int, sectors: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_refresh_import_rates(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoRefreshImportRatesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_REFRESH_IMPORT_RATES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
