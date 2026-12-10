import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataAssetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAssetCacheEncodeHashProof.gd'

PROOF_KEYS = ['encode_hash_all_zero', 'encode_hash_length_52', 'encode_hash_alphabet_only', 'encode_hash_known_sequence', 'encode_hash_deterministic', 'encode_hash_short_input_errors', 'encode_hash_empty_input_errors', 'encode_hash_result_is_string']

EXPECTED_EXPRS = ['    public static String encodeHash(byte[] data){', '        if(data.length != 32) throw new IllegalArgumentException("Data must be exactly 32 bytes (length: " + data.length + ")");', '        return new String(out);', 'public class DataAssetCache{']

INPUT_SYMBOLS = ['source_data_asset_cache_encode_hash_state_input.data', 'source_data_asset_cache_encode_hash_state_result.hash', 'source_data_asset_cache_encode_hash_state_result.error']


class C08DataAssetCacheEncodeHashTests(unittest.TestCase):
    def test_c08_data_asset_cache_encode_hash_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataAssetCache.encodeHash(byte[]) (mod/DataAssetCache.java) is one
        # of the two methods of N2664 (batch C8-37, C8-31 SLOT-C4, Tier C):
        #     public static String encodeHash(byte[] data){
        #         if(data.length != 32) throw new IllegalArgumentException("Data must be exactly 32 bytes (length: " + data.length + ")");
        #         ...
        #         return new String(out);
        #     }
        # The N2664 ledger entry is shared by both bundled methods, so
        # this test asserts its own method/symbols/proof are present in
        # the combined entry (combined java_method, godot_owner and
        # runtime_proof use the "; " separator precedent of
        # N1800/N2585/N2603/N2604/N2605/N2608/N2623/N2624/N2625/N2626/
        # N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/
        # N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644/N2645/N2646/
        # N2647/N2648/N2649/N2650/N2651/N2652/N2653/N2654/N2655/N2656/
        # N2657/N2658/N2659/N2660/N2661/N2662/N2663).
        self.assertIn(
            'DataAssetCache.encodeHash(byte[])',
            ledger['N2664']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2664']['source_symbols'],
                )
        self.assertIn(
            'SourceDataAssetState.source_data_asset_cache_encode_hash_state',
            ledger['N2664']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataAssetCacheEncodeHashProof',
            ledger['N2664']['runtime_proof'],
        )
        for name in ['test_c08_data_asset_cache_encode_hash_registration', 'test_all_c08_data_asset_cache_encode_hash_input_evidence_is_exact', 'test_data_asset_cache_encode_hash_state', 'test_reference_graph_and_actual_c08_data_asset_cache_encode_hash']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2664']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_encode_hash_state'))
        self.assertTrue(ledger['N2664']['deferred_exprs'])

    def test_all_c08_data_asset_cache_encode_hash_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataAssetState.source_data_asset_cache_encode_hash_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataAssetCache.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2664']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_asset_cache_encode_hash_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # DataAssetCache.encodeHash(byte[]) (mod/DataAssetCache.java):
        # the GD function follows the frame of the
        # C8-31 SLOT-C4 draft: the 32 digest bytes arrive
        # precomputed as an Array of ints; GD implements the
        # base32-without-padding algorithm itself (the same
        # algorithm N2645 inlined in hashData -- this slice
        # DUPLICATES it, it does not refactor N2645).
        # Function order in the GD file follows the Java order:
        # get(byte[]) (Java 47) first, then encodeHash (Java 52),
        # both after get(String) (Java 42, N2651).
        self.assertIn('static func source_data_asset_cache_encode_hash_state(data: Array) -> Dictionary:', state_text)
        self.assertIn('return {"hash": encoded}', state_text)
        self.assertLess(state_text.index('static func source_data_asset_cache_get_array_state'), state_text.index('static func source_data_asset_cache_encode_hash_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_asset_cache_encode_hash(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAssetCacheEncodeHashProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_ASSET_CACHE_ENCODE_HASH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
