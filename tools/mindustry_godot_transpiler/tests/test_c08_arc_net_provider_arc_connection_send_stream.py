import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderArcConnectionSendStreamProof.gd'

PROOF_KEYS = ['listener_chunk_1024', 'begin_total_from_available', 'begin_type_packet_id', 'id_read_after_send_tcp', 'chunks_wrapped_with_id', 'empty_stream_begin_only', 'chunk_data_verbatim', 'ops_order_listener_begin_chunks']

EXPECTED_EXPRS = ['        public void sendStream(Streamable stream){', '            connection.addListener(new InputStreamSender(stream.stream, 1024){', '                int id;', '                protected void start(){', '                    StreamBegin begin = new StreamBegin();', '                    begin.total = stream.stream.available();', '                    begin.type = Net.getPacketId(stream);', '                    connection.sendTCP(begin);', '                    id = begin.id;', '                protected Object next(byte[] bytes){', '                    StreamChunk chunk = new StreamChunk();', '                    chunk.id = id;', '                    chunk.data = bytes;', '                    return chunk; //wrap the byte[] with an object so the receiving side knows how to handle it.']

INPUT_SYMBOLS = ['source_arc_net_provider_arc_connection_send_stream_state_input.stream', 'source_arc_net_provider_arc_connection_send_stream_state_input.available', 'source_arc_net_provider_arc_connection_send_stream_state_input.packet_id', 'source_arc_net_provider_arc_connection_send_stream_state_input.begin_id', 'source_arc_net_provider_arc_connection_send_stream_state_input.chunks', 'source_arc_net_provider_arc_connection_send_stream_state_result.ops', 'source_arc_net_provider_arc_connection_send_stream_state_result.listener_chunk_size', 'source_arc_net_provider_arc_connection_send_stream_state_result.begin_total', 'source_arc_net_provider_arc_connection_send_stream_state_result.begin_type', 'source_arc_net_provider_arc_connection_send_stream_state_result.stream_id', 'source_arc_net_provider_arc_connection_send_stream_state_result.chunk_count']


class C08ArcNetProviderArcConnectionSendStreamTests(unittest.TestCase):
    def test_c08_arc_net_provider_arc_connection_send_stream_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.ArcConnection.sendStream(Streamable)', ledger['N2900']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2900']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_arc_connection_send_stream_state', ledger['N2900']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderArcConnectionSendStreamProof', ledger['N2900']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_arc_connection_send_stream_registration', 'test_all_c08_arc_net_provider_arc_connection_send_stream_input_evidence_is_exact', 'test_arc_net_provider_arc_connection_send_stream_state', 'test_reference_graph_and_actual_c08_arc_net_provider_arc_connection_send_stream']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2900']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_arc_connection_send_stream_state'))
        self.assertTrue(ledger['N2900']['deferred_exprs'])
        self.assertTrue(any('InputStreamSender' in d for d in ledger['N2900']['deferred_exprs']))

    def test_all_c08_arc_net_provider_arc_connection_send_stream_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_arc_connection_send_stream_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2900']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_arc_connection_send_stream_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_arc_connection_send_stream_state(', state)
        self.assertLess(state.index('static func source_arc_net_provider_close_server_state('), state.index('static func source_arc_net_provider_arc_connection_send_stream_state('))
        self.assertLess(state.index('static func source_arc_net_provider_arc_connection_send_stream_state('), state.index('static func source_arc_net_provider_arc_connection_send_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_arc_connection_send_stream(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderArcConnectionSendStreamProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_ARC_CONNECTION_SEND_STREAM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
