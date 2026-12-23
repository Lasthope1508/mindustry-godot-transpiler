import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIOLoadAssetsProof.gd'

PROOF_KEYS = ['ops_order_adds_in_order', 'zero_amount_noop', 'negative_amount_noop', 'negative_len_throws', 'short_chunk_eof_propagates_partial', 'closed_channel_swallowed_partial', 'closed_at_amount_swallowed', 'extra_bytes_not_consumed']

EXPECTED_EXPRS = ['    public static void loadAssets(InputStream is) throws IOException{', '                int len = stream.readInt();', '                assetCache.add(bytes);', '        }catch(ClosedChannelException ignored){', '            //happens when the input stream is closed externally']

INPUT_SYMBOLS = ['source_network_io_load_assets_state_input.amount', 'source_network_io_load_assets_state_input.chunks', 'source_network_io_load_assets_state_input.throw_at', 'source_network_io_load_assets_state_result.ops', 'source_network_io_load_assets_state_result.added', 'source_network_io_load_assets_state_result.error', 'source_network_io_load_assets_state_result.closed_ignored']


class C08NetworkIoLoadAssetsTests(unittest.TestCase):
    def test_c08_network_io_load_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.loadAssets(InputStream)', ledger['N2896']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2896']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_load_assets_state', ledger['N2896']['godot_owner'])
        self.assertIn('/root/C08NetworkIOLoadAssetsProof', ledger['N2896']['runtime_proof'])
        for name in ['test_c08_network_io_load_assets_registration', 'test_all_c08_network_io_load_assets_input_evidence_is_exact', 'test_network_io_load_assets_state', 'test_reference_graph_and_actual_c08_network_io_load_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2896']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_load_assets_state'))
        self.assertTrue(ledger['N2896']['deferred_exprs'])

    def test_all_c08_network_io_load_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_load_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2896']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_load_assets_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_load_assets_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_load_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIOLoadAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_LOAD_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
