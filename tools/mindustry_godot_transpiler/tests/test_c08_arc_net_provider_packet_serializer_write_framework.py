import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderPacketSerializerWriteFrameworkProof.gd'

PROOF_KEYS = ['ping_reply', 'ping_not_reply', 'discover_and_keep_alive', 'register_udp_tcp', 'unknown_kind_silent_noop', 'ping_id_int32_bounds', 'throw_truncates', 'throw_first_byte']

EXPECTED_EXPRS = ['        public void writeFramework(ByteBuffer buffer, FrameworkMessage message){', '            if(message instanceof Ping p){', '                buffer.put((byte)0);', '                buffer.putInt(p.id);', '                buffer.put(p.isReply ? 1 : (byte)0);', '            }else if(message instanceof DiscoverHost){', '                buffer.put((byte)1);', '            }else if(message instanceof KeepAlive){', '                buffer.put((byte)2);', '            }else if(message instanceof RegisterUDP p){', '                buffer.put((byte)3);', '                buffer.putInt(p.connectionID);', '            }else if(message instanceof RegisterTCP p){', '                buffer.put((byte)4);']

INPUT_SYMBOLS = ['source_arc_net_provider_packet_serializer_write_framework_state_input.kind', 'source_arc_net_provider_packet_serializer_write_framework_state_input.ping_id', 'source_arc_net_provider_packet_serializer_write_framework_state_input.is_reply', 'source_arc_net_provider_packet_serializer_write_framework_state_input.connection_id', 'source_arc_net_provider_packet_serializer_write_framework_state_input.buffer_position', 'source_arc_net_provider_packet_serializer_write_framework_state_input.throw_at', 'source_arc_net_provider_packet_serializer_write_framework_state_input.throw_error', 'source_arc_net_provider_packet_serializer_write_framework_state_result.ops', 'source_arc_net_provider_packet_serializer_write_framework_state_result.error', 'source_arc_net_provider_packet_serializer_write_framework_state_result.written', 'source_arc_net_provider_packet_serializer_write_framework_state_result.final_position']


class C08ArcNetProviderPacketSerializerWriteFrameworkTests(unittest.TestCase):
    def test_c08_arc_net_provider_packet_serializer_write_framework_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.PacketSerializer.writeFramework(ByteBuffer,FrameworkMessage)', ledger['N2894']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2894']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_packet_serializer_write_framework_state', ledger['N2894']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderPacketSerializerWriteFrameworkProof', ledger['N2894']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_packet_serializer_write_framework_registration', 'test_all_c08_arc_net_provider_packet_serializer_write_framework_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_write_framework_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_write_framework']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2894']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_write_framework_state'))
        self.assertTrue(ledger['N2894']['deferred_exprs'])

    def test_all_c08_arc_net_provider_packet_serializer_write_framework_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_write_framework_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2894']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_packet_serializer_write_framework_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_packet_serializer_write_framework_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_write_framework(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderPacketSerializerWriteFrameworkProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_WRITE_FRAMEWORK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
