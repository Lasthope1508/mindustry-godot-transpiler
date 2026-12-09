import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetGetFullPathProof.gd'

PROOF_KEYS = ['get_full_path_value', 'get_full_path_is_string', 'get_full_path_idempotent', 'get_full_path_returns_string', 'get_full_path_result_has_key', 'get_full_path_result_size_one', 'get_full_path_length', 'get_full_path_slashes']

EXPECTED_EXPRS = ['    public String getFullPath(){', '        return getType().folder + "/" + type.folderName + "/" + path;', 'public class ContentAsset extends DataAsset{']

INPUT_SYMBOLS = ['source_content_asset_get_full_path_input.type_folder', 'source_content_asset_get_full_path_input.folder_name', 'source_content_asset_get_full_path_input.path', 'source_content_asset_get_full_path_result.full_path']


class C08ContentAssetGetFullPathTests(unittest.TestCase):
    def test_c08_content_asset_get_full_path_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentAsset.getFullPath() (core/src/mindustry/mod/data/ContentAsset.java) is one of the seven
        # bundled methods of N2640 (batch C8-32,
        # C8-29 SLOT-A22, Tier A,
        # the mixed singles x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
        #     public String getFullPath(){
        #         return getType().folder + "/" + type.folderName + "/" + path;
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
            'ContentAsset.getFullPath()',
            ledger['N2640']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2640']['source_symbols'])
        self.assertIn(
            'SourceDataAssetState.source_content_asset_get_full_path_state',
            ledger['N2640']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentAssetGetFullPathProof',
            ledger['N2640']['runtime_proof'],
        )
        for name in ['test_c08_content_asset_get_full_path_registration', 'test_all_c08_content_asset_get_full_path_input_evidence_is_exact', 'test_content_asset_get_full_path_state', 'test_reference_graph_and_actual_c08_content_asset_get_full_path']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2640']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_get_full_path_state'))
        self.assertTrue(ledger['N2640']['deferred_exprs'])

    def test_all_c08_content_asset_get_full_path_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_get_full_path_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2640']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_get_full_path_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # ContentAsset.getFullPath() (core/src/mindustry/mod/data/ContentAsset.java)
        #     public String getFullPath(){
        #         return getType().folder + "/" + type.folderName + "/" + path;
        # Frame: getType() was ported in N2621 (A6); the frame hands the type folder,
        # the type folder name and the path already read; GD only joins them with "/".
        # This is the ContentAsset override -- DataAsset.getFullPath() (N2621) has no
        # folderName segment and its own GD function.
        for line in [
'static func source_content_asset_get_full_path_state(type_folder: String, folder_name: String, path: String) -> Dictionary:',
'	return {"full_path": type_folder + "/" + folder_name + "/" + path}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_content_asset_get_full_path_state("),
            state.index("static func source_patch_asset_to_string_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_get_full_path(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetGetFullPathProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_GET_FULL_PATH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
