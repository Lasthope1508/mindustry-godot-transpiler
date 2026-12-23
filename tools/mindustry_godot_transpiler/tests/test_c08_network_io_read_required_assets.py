import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIOReadRequiredAssetsProof.gd'

PROOF_KEYS = ['result_encoded_in_order', 'ops_order', 'zero_amount_empty', 'negative_amount_empty_no_throw', 'short_chunk_eof_wraps_partial', 'only_first_32_consumed', 'io_throw_at_amount_wraps', 'missing_chunk_eof']

EXPECTED_EXPRS = ['    public static Seq<String> readRequiredAssets(InputStream is){', '        Seq<String> result = new Seq<>();', '        byte[] bytes = new byte[32];', '            int amount = stream.readInt();', '                stream.readFully(bytes);', '                result.add(DataAssetCache.encodeHash(bytes));']

INPUT_SYMBOLS = ['source_network_io_read_required_assets_state_input.amount', 'source_network_io_read_required_assets_state_input.hash_chunks', 'source_network_io_read_required_assets_state_input.throw_at', 'source_network_io_read_required_assets_state_result.ops', 'source_network_io_read_required_assets_state_result.result', 'source_network_io_read_required_assets_state_result.error']


class C08NetworkIoReadRequiredAssetsTests(unittest.TestCase):
    def test_c08_network_io_read_required_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.readRequiredAssets(InputStream)', ledger['N2895']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2895']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_read_required_assets_state', ledger['N2895']['godot_owner'])
        self.assertIn('/root/C08NetworkIOReadRequiredAssetsProof', ledger['N2895']['runtime_proof'])
        for name in ['test_c08_network_io_read_required_assets_registration', 'test_all_c08_network_io_read_required_assets_input_evidence_is_exact', 'test_network_io_read_required_assets_state', 'test_reference_graph_and_actual_c08_network_io_read_required_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2895']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_read_required_assets_state'))
        self.assertTrue(ledger['N2895']['deferred_exprs'])

    def test_all_c08_network_io_read_required_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_read_required_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2895']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_read_required_assets_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_read_required_assets_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_read_required_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIOReadRequiredAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_READ_REQUIRED_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
