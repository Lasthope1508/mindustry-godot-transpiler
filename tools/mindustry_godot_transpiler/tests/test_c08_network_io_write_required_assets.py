import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIOWriteRequiredAssetsProof.gd'

PROOF_KEYS = ['ops_order', 'empty_writes_zero', 'missing_hash_throws_with_path', 'short_hash_written_verbatim', 'null_asset_npe_partial', 'null_assets_npe_no_write', 'io_throw_wraps_runtime', 'index_order_preserved']

EXPECTED_EXPRS = ['    public static void writeRequiredAssets(OutputStream os, Seq<DataAsset> assets){', '            stream.writeInt(assets.size);', "            //can't use iterator as this seq might be accessed by multiple threads", '            for(int i = 0; i < assets.size; i ++){', '                var asset = assets.get(i);', '                if(asset.byteHash == null) throw new RuntimeException("Invalid asset (missing hash): " + asset.path);', '                stream.write(asset.byteHash);']

INPUT_SYMBOLS = ['source_network_io_write_required_assets_state_input.assets', 'source_network_io_write_required_assets_state_input.throw_at', 'source_network_io_write_required_assets_state_result.ops', 'source_network_io_write_required_assets_state_result.written', 'source_network_io_write_required_assets_state_result.error']


class C08NetworkIoWriteRequiredAssetsTests(unittest.TestCase):
    def test_c08_network_io_write_required_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.writeRequiredAssets(OutputStream,Seq<DataAsset>)', ledger['N2895']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2895']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_write_required_assets_state', ledger['N2895']['godot_owner'])
        self.assertIn('/root/C08NetworkIOWriteRequiredAssetsProof', ledger['N2895']['runtime_proof'])
        for name in ['test_c08_network_io_write_required_assets_registration', 'test_all_c08_network_io_write_required_assets_input_evidence_is_exact', 'test_network_io_write_required_assets_state', 'test_reference_graph_and_actual_c08_network_io_write_required_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2895']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_write_required_assets_state'))
        self.assertTrue(ledger['N2895']['deferred_exprs'])

    def test_all_c08_network_io_write_required_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_write_required_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2895']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_write_required_assets_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_write_required_assets_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_write_required_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIOWriteRequiredAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_WRITE_REQUIRED_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
