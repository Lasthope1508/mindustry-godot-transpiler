import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderPacketSerializerWriteProof.gd'

PROOF_KEYS = ['raw_and_framework', 'non_packet_and_unknown_throw', 'small_packet_direct', 'length_36_compresses', 'large_packet_compressed', 'stream_chunk_always_direct', 'short_length_overflow_throws', 'throw_truncates']

EXPECTED_EXPRS = ['        public void write(ByteBuffer byteBuffer, Object o){', '            //write raw buffer', '            if(o instanceof ByteBuffer raw){', '                byteBuffer.put(raw);', '            }else if(o instanceof FrameworkMessage msg){', '                byteBuffer.put((byte)-2); //code for framework message', '                writeFramework(byteBuffer, msg);', '                if(!(o instanceof Packet pack)) throw new RuntimeException("All sent objects must extend Packet! Class: " + o.getClass());', '                byte id = Net.getPacketId(pack);', '                byteBuffer.put(id);', '                var temp = decompressBuffer.get();', '                temp.limit(temp.capacity());', '                pack.write(writes.get());', '                short length = (short)temp.position();', '                //write length, uncompressed', '                byteBuffer.putShort(length);', "                //don't bother with small packets", '                if(length < 36 || pack instanceof StreamChunk){', '                    //write direct contents...', '                    byteBuffer.put((byte)0); //0 = no compression', '                    byteBuffer.put(temp.array(), 0, length);', '                    byteBuffer.put((byte)1); //1 = compression', '                    //write compressed data; this does not modify position!', '                    int written = compressor.compress(temp, 0, temp.position(), byteBuffer, byteBuffer.position(), byteBuffer.remaining());', '                    //skip to indicate the written, compressed data', '                    byteBuffer.position(byteBuffer.position() + written);']

INPUT_SYMBOLS = ['source_arc_net_provider_packet_serializer_write_state_input.kind', 'source_arc_net_provider_packet_serializer_write_state_input.raw', 'source_arc_net_provider_packet_serializer_write_state_input.raw_remaining', 'source_arc_net_provider_packet_serializer_write_state_input.msg', 'source_arc_net_provider_packet_serializer_write_state_input.framework_written', 'source_arc_net_provider_packet_serializer_write_state_input.pack', 'source_arc_net_provider_packet_serializer_write_state_input.pack_class', 'source_arc_net_provider_packet_serializer_write_state_input.packet_id', 'source_arc_net_provider_packet_serializer_write_state_input.temp_position', 'source_arc_net_provider_packet_serializer_write_state_input.is_stream_chunk', 'source_arc_net_provider_packet_serializer_write_state_input.compressed_written', 'source_arc_net_provider_packet_serializer_write_state_input.buffer_position', 'source_arc_net_provider_packet_serializer_write_state_input.throw_at', 'source_arc_net_provider_packet_serializer_write_state_input.throw_error', 'source_arc_net_provider_packet_serializer_write_state_result.ops', 'source_arc_net_provider_packet_serializer_write_state_result.error', 'source_arc_net_provider_packet_serializer_write_state_result.final_position', 'source_arc_net_provider_packet_serializer_write_state_result.length']


class C08ArcNetProviderPacketSerializerWriteTests(unittest.TestCase):
    def test_c08_arc_net_provider_packet_serializer_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.PacketSerializer.write(ByteBuffer,Object)', ledger['N2891']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2891']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_packet_serializer_write_state', ledger['N2891']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderPacketSerializerWriteProof', ledger['N2891']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_packet_serializer_write_registration', 'test_all_c08_arc_net_provider_packet_serializer_write_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_write_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2891']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_write_state'))
        self.assertTrue(ledger['N2891']['deferred_exprs'])

    def test_all_c08_arc_net_provider_packet_serializer_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2891']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_packet_serializer_write_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_packet_serializer_write_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderPacketSerializerWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
