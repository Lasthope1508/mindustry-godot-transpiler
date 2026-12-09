import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PATCHER_STATE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetCacheHasProof.gd'

PROOF_KEYS = [
    "data_asset_cache_has_present_true",
    "data_asset_cache_has_absent_false",
    "data_asset_cache_has_true_is_bool",
    "data_asset_cache_has_false_is_bool",
    "data_asset_cache_has_idempotent",
    "data_asset_cache_has_returns_bool",
    "data_asset_cache_has_result_has_key",
    "data_asset_cache_has_result_size_one",
]

EXPECTED_EXPRS = [
    "    public boolean has(String hash){",
    "        return get(hash) != null;",
    "public class DataAssetCache{",
]

INPUT_SYMBOLS = [
    "source_data_asset_cache_has_state_input.present",
    "source_data_asset_cache_has_state_result.has",
]


class C08DataAssetCacheHasTests(unittest.TestCase):
    def test_c08_data_asset_cache_has_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataAssetCache.has(String) (core/src/mindustry/mod/DataAssetCache.java) is one of the thirteen
        # bundled methods of N2631 (batch C8-31,
        # C8-29 SLOT-A13, Tier A,
        # draft section 1 -- the whole mod singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2631 ports DataAssetCache.has(String), DataPatcher.getAddedContent(), DataPatcher.isPatched(Object), Mod.getConfigFolder(), Mod.getConfig(), Mods.getConfig(Mod), Scripts.getClass(Object), Scripts.newFloats(int), ContentAsset.getData(), PatchAsset.getData(), DataAssetType.create(), DataAssetType.localized(), ImageAsset.isGenerated()):
        #     public boolean has(String hash){
        #         return get(hash) != null;
        # The N2631 ledger entry is shared by all thirteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630).
        self.assertIn(
            'DataAssetCache.has(String)',
            ledger['N2631']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2631']['source_symbols'])
        self.assertIn(
            'SourceDataPatcherState.source_data_asset_cache_has_state',
            ledger['N2631']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataAssetCacheHasProof',
            ledger['N2631']['runtime_proof'],
        )
        for name in [
        "test_c08_data_asset_cache_has_registration",
        "test_all_c08_data_asset_cache_has_input_evidence_is_exact",
        "test_data_asset_cache_has_state",
        "test_reference_graph_and_actual_c08_data_asset_cache_has",
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2631']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_asset_cache_has_state'))
        self.assertTrue(ledger['N2631']['deferred_exprs'])

    def test_all_c08_data_asset_cache_has_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_asset_cache_has_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataAssetCache.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2631']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_cache_has_state(self):
        state = PATCHER_STATE.read_text(encoding='utf-8')
        # DataAssetCache.has(String) (core/src/mindustry/mod/DataAssetCache.java)
        # get(String) is a map lookup (hashToFile.get, DataAssetCache.java:42-44); the frame hands the null-ness precomputed as `present`.
        for line in [
        "static func source_data_asset_cache_has_state(present: bool) -> Dictionary:",
        "\treturn {\"has\": present}",
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # and before static func source_data_patcher_is_patched_state(patched: bool) -> Dictionary:.
        self.assertLess(
            state.index("static func source_data_asset_cache_has_state(present: bool) -> Dictionary:"),
            state.index("static func source_data_patcher_is_patched_state(patched: bool) -> Dictionary:"),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_cache_has(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetCacheHasProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_CACHE_HAS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
