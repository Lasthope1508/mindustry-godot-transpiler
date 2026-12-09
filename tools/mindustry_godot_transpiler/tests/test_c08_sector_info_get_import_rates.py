import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoGetImportRatesProof.gd'

PROOF_KEYS = ['get_import_rates_value', 'get_import_rates_is_array', 'get_import_rates_idempotent', 'get_import_rates_returns_array', 'get_import_rates_result_has_key', 'get_import_rates_result_size_one', 'get_import_rates_empty', 'get_import_rates_length']

EXPECTED_EXPRS = ['    public float[] getImportRates(Planet planet){', '        if(importRateCache == null){', '        return importRateCache;', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_get_import_rates_input.import_rates', 'source_sector_info_get_import_rates_result.import_rates']


class C08SectorInfoGetImportRatesTests(unittest.TestCase):
    def test_c08_sector_info_get_import_rates_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorInfo.getImportRates(Planet) (core/src/mindustry/game/SectorInfo.java) is one of the seven
        # bundled methods of N2640 (batch C8-32,
        # C8-29 SLOT-A22, Tier A,
        # the mixed singles x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
        #     public float[] getImportRates(Planet planet){
        #         if(importRateCache == null){
        #             refreshImportRates(planet);
        #         }
        #         return importRateCache;
        # The N2640 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639).
        self.assertIn(
            'SectorInfo.getImportRates(Planet)',
            ledger['N2640']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2640']['source_symbols'])
        self.assertIn(
            'SourceSectorInfoState.source_sector_info_get_import_rates_state',
            ledger['N2640']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorInfoGetImportRatesProof',
            ledger['N2640']['runtime_proof'],
        )
        for name in ['test_c08_sector_info_get_import_rates_registration', 'test_all_c08_sector_info_get_import_rates_input_evidence_is_exact', 'test_sector_info_get_import_rates_state', 'test_reference_graph_and_actual_c08_sector_info_get_import_rates']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2640']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_get_import_rates_state'))
        self.assertTrue(ledger['N2640']['deferred_exprs'])

    def test_all_c08_sector_info_get_import_rates_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_get_import_rates_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2640']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_get_import_rates_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # SectorInfo.getImportRates(Planet) (core/src/mindustry/game/SectorInfo.java)
        #     public float[] getImportRates(Planet planet){
        #         if(importRateCache == null){
        #             refreshImportRates(planet);
        #         }
        #         return importRateCache;
        # Frame: The import-rate cache is precomputed (refreshImportRates is a void
        # cache-mutating side effect and is NOT ported); GD echoes the array.
        for line in [
'static func source_sector_info_get_import_rates_state(import_rates: Array) -> Dictionary:',
'	return {"import_rates": import_rates}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_sector_info_has_export_state("),
            state.index("static func source_sector_info_get_import_rates_state("),
        )
        self.assertLess(
            state.index("static func source_sector_info_get_import_rates_state("),
            state.index("static func source_sector_info_get_import_rate_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_get_import_rates(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoGetImportRatesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_GET_IMPORT_RATES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
