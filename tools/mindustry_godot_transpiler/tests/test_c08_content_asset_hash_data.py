import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentAssetHashDataProof.gd'

PROOF_KEYS = ['hash_data_value', 'hash_data_is_string', 'hash_data_idempotent', 'hash_data_returns_string', 'hash_data_result_has_key', 'hash_data_result_size_one', 'hash_data_empty', 'hash_data_length']

EXPECTED_EXPRS = ['    public String hashData(){', '        return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));', 'public class ContentAsset extends DataAsset{']

INPUT_SYMBOLS = ['source_content_asset_hash_data_input.type_name', 'source_content_asset_hash_data_input.data', 'source_content_asset_hash_data_result.hash']


class C08ContentAssetHashDataTests(unittest.TestCase):
    def test_c08_content_asset_hash_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentAsset.hashData() (core/src/mindustry/mod/data/ContentAsset.java) is one of the six
        # bundled methods of N2645 (batch C8-33,
        # C8-29 SLOT-B12, Tier B,
        # the mixed singles x6 bundle
        # bundles into one slice number: same frame style,
        # MIRROR java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
        #     public String hashData(){
        #         return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));
        #     }
        # The N2645 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644).
        self.assertIn(
            'ContentAsset.hashData()',
            ledger['N2645']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2645']['source_symbols'])
        self.assertIn(
            'SourceDataAssetState.source_content_asset_hash_data_state',
            ledger['N2645']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentAssetHashDataProof',
            ledger['N2645']['runtime_proof'],
        )
        for name in ['test_c08_content_asset_hash_data_registration', 'test_all_c08_content_asset_hash_data_input_evidence_is_exact', 'test_content_asset_hash_data_state', 'test_reference_graph_and_actual_c08_content_asset_hash_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2645']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_hash_data_state'))
        self.assertTrue(ledger['N2645']['deferred_exprs'])

    def test_all_c08_content_asset_hash_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_content_asset_hash_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/data/ContentAsset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2645']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_asset_hash_data_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # ContentAsset.hashData() (ContentAsset.java:35-36):
        #     public String hashData(){
        #         return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));
        #     }
        # Frame: GD ports both helpers for real -- SHA-256
        # via Godot HashingContext (same standard) and
        # DataAssetCache.encodeHash (DataAssetCache.java:52+)
        # verbatim: base32 without padding over the 32
        # digest bytes (alphabet ABCDEFGHIJKLMNOPQRSTUVWXYZ234567),
        # 6 groups of 5 bytes -> 8 chars plus the last 2
        # bytes -> 4 chars, 52 chars total. Strings.sha256
        # hashes the UTF-8 bytes of the string.
        for line in [
'static func source_content_asset_hash_data_state(type_name: String, data: String) -> Dictionary:',
'\treturn {"hash": type_name + "_" + encoded}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: hashData (ContentAsset.java:35) sits before
        # getFullPath (Java 46) in the ContentAsset family.
        self.assertLess(
            state.index('static func source_content_asset_hash_data_state('),
            state.index('static func source_content_asset_get_full_path_state('),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_asset_hash_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentAssetHashDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_ASSET_HASH_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
