import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoSectorDataMatchesProof.gd'

PROOF_KEYS = ['sector_data_matches_value', 'sector_data_matches_is_bool', 'sector_data_matches_idempotent', 'sector_data_matches_returns_bool', 'sector_data_matches_result_has_key', 'sector_data_matches_result_size_one', 'sector_data_matches_mismatch_false', 'sector_data_matches_null_preset']

EXPECTED_EXPRS = ['    public boolean sectorDataMatches(Sector sector){', '        if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){', '        return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_sector_data_matches_input.preset_present', 'source_sector_info_sector_data_matches_input.map_width', 'source_sector_info_sector_data_matches_input.map_height', 'source_sector_info_sector_data_matches_input.last_width', 'source_sector_info_sector_data_matches_input.last_height', 'source_sector_info_sector_data_matches_input.preset_name', 'source_sector_info_sector_data_matches_input.last_preset_name', 'source_sector_info_sector_data_matches_result.matches']


class C08SectorInfoSectorDataMatchesTests(unittest.TestCase):
    def test_c08_sector_info_sector_data_matches_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorInfo.sectorDataMatches(Sector) (core/src/mindustry/game/SectorInfo.java) is one of the seven
        # bundled methods of N2640 (batch C8-32,
        # C8-29 SLOT-A22, Tier A,
        # the mixed singles x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
        #     public boolean sectorDataMatches(Sector sector){
        #         if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){
        #             return false;
        #         }
        #         return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);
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
            'SectorInfo.sectorDataMatches(Sector)',
            ledger['N2640']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2640']['source_symbols'])
        self.assertIn(
            'SourceSectorInfoState.source_sector_info_sector_data_matches_state',
            ledger['N2640']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorInfoSectorDataMatchesProof',
            ledger['N2640']['runtime_proof'],
        )
        for name in ['test_c08_sector_info_sector_data_matches_registration', 'test_all_c08_sector_info_sector_data_matches_input_evidence_is_exact', 'test_sector_info_sector_data_matches_state', 'test_reference_graph_and_actual_c08_sector_info_sector_data_matches']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2640']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_sector_data_matches_state'))
        self.assertTrue(ledger['N2640']['deferred_exprs'])

    def test_all_c08_sector_info_sector_data_matches_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_sector_data_matches_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2640']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_sector_data_matches_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # SectorInfo.sectorDataMatches(Sector) (core/src/mindustry/game/SectorInfo.java)
        #     public boolean sectorDataMatches(Sector sector){
        #         if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){
        #             return false;
        #         }
        #         return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);
        # Frame: The frame hands the preset presence, the preset map width/height,
        # the last saved width/height and the preset names already read; Structs.eq
        # is a null-safe comparison and GD == is null-safe too.
        for line in [
'static func source_sector_info_sector_data_matches_state(preset_present: bool, map_width: int, map_height: int, last_width: int, last_height: int, preset_name: Variant, last_preset_name: Variant) -> Dictionary:',
'	return {"matches": false if (preset_present and (map_width != last_width or map_height != last_height)) else (preset_name == last_preset_name)}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_sector_info_sector_data_matches_state("),
            state.index("static func source_sector_info_get_export_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_sector_data_matches(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoSectorDataMatchesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_SECTOR_DATA_MATCHES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
