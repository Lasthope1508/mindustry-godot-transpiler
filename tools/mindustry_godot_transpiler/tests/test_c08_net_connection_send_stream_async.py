import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetConnectionSendStreamAsyncProof.gd'

PROOF_KEYS = ['send_async_stream_identity', 'send_async_data_bytes', 'send_async_dispatch', 'send_async_matches_data_variant', 'send_async_empty_data', 'send_async_three_keys', 'send_async_data_is_packed', 'send_async_stream_passthrough']

EXPECTED_EXPRS = ['    public void sendStreamAsync(Streamable stream, ByteArrayOutputStream data){', '        //default implementation assumes async stream sending is allowed', '        sendStream(stream, data);', 'public abstract class NetConnection{']

INPUT_SYMBOLS = ['source_net_connection_send_stream_async_input.stream', 'source_net_connection_send_stream_async_input.data', 'source_net_connection_send_stream_async_result.stream', 'source_net_connection_send_stream_async_result.data', 'source_net_connection_send_stream_async_result.dispatch']


class C08NetConnectionSendStreamAsyncTests(unittest.TestCase):
    def test_c08_net_connection_send_stream_async_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetConnection.sendStreamAsync(Streamable, ByteArrayOutputStream)', ledger['N2694']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2694']['source_symbols'])
        self.assertIn('SourceNetState.source_net_connection_send_stream_async_state', ledger['N2694']['godot_owner'])
        self.assertIn('/root/C08NetConnectionSendStreamAsyncProof', ledger['N2694']['runtime_proof'])
        for name in ['test_c08_net_connection_send_stream_async_registration', 'test_all_c08_net_connection_send_stream_async_input_evidence_is_exact', 'test_net_connection_send_stream_async_state', 'test_reference_graph_and_actual_c08_net_connection_send_stream_async']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2694']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_connection_send_stream_async_state'))
        self.assertTrue(ledger['N2694']['deferred_exprs'])

    def test_all_c08_net_connection_send_stream_async_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_connection_send_stream_async_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetConnection.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2694']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_connection_send_stream_async_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_net_connection_send_stream_async_state(stream: Variant, data: PackedByteArray) -> Dictionary:', state_text)
        self.assertLess(state_text.index('source_net_connection_kick_message_duration_state'), state_text.index('source_net_connection_send_stream_async_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_connection_send_stream_async(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetConnectionSendStreamAsyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CONNECTION_SEND_STREAM_ASYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
