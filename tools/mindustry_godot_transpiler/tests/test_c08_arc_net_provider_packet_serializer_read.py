import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderPacketSerializerReadProof.gd'

PROOF_KEYS = ['zero_limit_null', 'framework_minus_two', 'invalid_endpoint_throws', 'uncompressed_advance_by_read', 'compressed_advance_to_limit', 'unsigned_length_nonzero_compression', 'unknown_id_npe', 'throw_truncates']

EXPECTED_EXPRS = ['        public Object read(ByteBuffer byteBuffer){', '            //fixes invalid 0-length packets on some servers', '            if(byteBuffer.limit() == 0) return null;', '            byte id = byteBuffer.get();', '            if(id == -2){', '                return readFramework(byteBuffer);', '                //read length int, followed by compressed lz4 data', '                Packet packet = Net.newPacket(id);', '                if(!packet.allow(net.server())) throw new RuntimeException("Invalid packet type for endpoint: " + packet.getClass());', '                var buffer = decompressBuffer.get();', '                int length = byteBuffer.getShort() & 0xffff;', '                byte compression = byteBuffer.get();', '                //no compression, copy over buffer', '                if(compression == 0){', '                    buffer.position(0).limit(length);', '                    buffer.put(byteBuffer.array(), byteBuffer.position(), length);', '                    buffer.position(0);', '                    packet.read(reads.get(), length);', '                    //move read packets forward', '                    byteBuffer.position(byteBuffer.position() + buffer.position());', '                    //decompress otherwise', '                    int compressedLength = byteBuffer.limit() - byteBuffer.position();', '                    decompressor.decompress(byteBuffer, byteBuffer.position(), compressedLength, buffer, 0, length);', '                    buffer.limit(length);', '                    //move buffer forward based on bytes read by decompressor', '                    byteBuffer.position(byteBuffer.position() + compressedLength);', '                return packet;']

INPUT_SYMBOLS = ['source_arc_net_provider_packet_serializer_read_state_input.buffer_limit', 'source_arc_net_provider_packet_serializer_read_state_input.buffer_position', 'source_arc_net_provider_packet_serializer_read_state_input.packet_id', 'source_arc_net_provider_packet_serializer_read_state_input.framework_result', 'source_arc_net_provider_packet_serializer_read_state_input.packet', 'source_arc_net_provider_packet_serializer_read_state_input.packet_class', 'source_arc_net_provider_packet_serializer_read_state_input.allow', 'source_arc_net_provider_packet_serializer_read_state_input.is_server', 'source_arc_net_provider_packet_serializer_read_state_input.length_short', 'source_arc_net_provider_packet_serializer_read_state_input.compression', 'source_arc_net_provider_packet_serializer_read_state_input.packet_read_position', 'source_arc_net_provider_packet_serializer_read_state_input.throw_at', 'source_arc_net_provider_packet_serializer_read_state_input.throw_error', 'source_arc_net_provider_packet_serializer_read_state_result.ops', 'source_arc_net_provider_packet_serializer_read_state_result.result', 'source_arc_net_provider_packet_serializer_read_state_result.error', 'source_arc_net_provider_packet_serializer_read_state_result.final_position', 'source_arc_net_provider_packet_serializer_read_state_result.length']


class C08ArcNetProviderPacketSerializerReadTests(unittest.TestCase):
    def test_c08_arc_net_provider_packet_serializer_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.PacketSerializer.read(ByteBuffer)', ledger['N2891']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2891']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_packet_serializer_read_state', ledger['N2891']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderPacketSerializerReadProof', ledger['N2891']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_packet_serializer_read_registration', 'test_all_c08_arc_net_provider_packet_serializer_read_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_read_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2891']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_read_state'))
        self.assertTrue(ledger['N2891']['deferred_exprs'])

    def test_all_c08_arc_net_provider_packet_serializer_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2891']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_packet_serializer_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_packet_serializer_read_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderPacketSerializerReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
