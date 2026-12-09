import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PatchAssetToStringProof.gd'

PROOF_KEYS = ['to_string_value', 'to_string_is_string', 'to_string_idempotent', 'to_string_returns_string', 'to_string_result_has_key', 'to_string_result_size_one', 'to_string_raw', 'to_string_pretty_passthrough']

EXPECTED_EXPRS = ['    public String toString(){', '        return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);', 'public class PatchAsset extends DataAsset{']

INPUT_SYMBOLS = ['source_patch_asset_to_string_input.is_object', 'source_patch_asset_to_string_input.patch', 'source_patch_asset_to_string_input.pretty', 'source_patch_asset_to_string_result.to_string']


class C08PatchAssetToStringTests(unittest.TestCase):
    def test_c08_patch_asset_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PatchAsset.toString() (core/src/mindustry/mod/data/PatchAsset.java) is one of the seven
        # bundled methods of N2640 (batch C8-32,
        # C8-29 SLOT-A22, Tier A,
        # the mixed singles x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
        #     public String toString(){
        #         return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);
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
            'PatchAsset.toString()',
            ledger['N2640']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2640']['source_symbols'])
        self.assertIn(
            'SourceDataAssetState.source_patch_asset_to_string_state',
            ledger['N2640']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PatchAssetToStringProof',
            ledger['N2640']['runtime_proof'],
        )
        for name in ['test_c08_patch_asset_to_string_registration', 'test_all_c08_patch_asset_to_string_input_evidence_is_exact', 'test_patch_asset_to_string_state', 'test_reference_graph_and_actual_c08_patch_asset_to_string']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2640']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_patch_asset_to_string_state'))
        self.assertTrue(ledger['N2640']['deferred_exprs'])

    def test_all_c08_patch_asset_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_patch_asset_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/PatchAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2640']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_patch_asset_to_string_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # PatchAsset.toString() (core/src/mindustry/mod/data/PatchAsset.java)
        #     public String toString(){
        #         return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);
        # Frame: json.prettyPrint (JsonIO family F2) is precomputed; GD only picks
        # the pretty string when the JSON is an object, else the raw patch.
        # This is the PatchAsset override -- DataAsset.toString() (N2621) is a
        # different method and is NOT this slice.
        for line in [
'static func source_patch_asset_to_string_state(is_object: bool, patch: String, pretty: String) -> Dictionary:',
'	return {"to_string": pretty if is_object else patch}',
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

    def test_reference_graph_and_actual_c08_patch_asset_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PatchAssetToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PATCH_ASSET_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
