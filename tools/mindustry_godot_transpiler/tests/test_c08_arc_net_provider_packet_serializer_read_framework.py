import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderPacketSerializerReadFrameworkProof.gd'

PROOF_KEYS = ['ping_reply', 'is_reply_only_byte_1', 'discover_keep_alive_singletons', 'register_udp_tcp', 'unknown_id_throws', 'ping_id_int32_bounds', 'throw_truncates', 'throw_first_byte']

EXPECTED_EXPRS = ['        public FrameworkMessage readFramework(ByteBuffer buffer){', '            byte id = buffer.get();', '            if(id == 0){', '                Ping p = new Ping();', '                p.id = buffer.getInt();', '                p.isReply = buffer.get() == 1;', '                return p;', '            }else if(id == 1){', '                return FrameworkMessage.discoverHost;', '            }else if(id == 2){', '                return FrameworkMessage.keepAlive;', '            }else if(id == 3){', '                RegisterUDP p = new RegisterUDP();', '                p.connectionID = buffer.getInt();', '            }else if(id == 4){', '                RegisterTCP p = new RegisterTCP();', '                p.connectionID = buffer.getInt();', '                throw new RuntimeException("Unknown framework message!");']

INPUT_SYMBOLS = ['source_arc_net_provider_packet_serializer_read_framework_state_input.framework_id', 'source_arc_net_provider_packet_serializer_read_framework_state_input.ping_id', 'source_arc_net_provider_packet_serializer_read_framework_state_input.is_reply_byte', 'source_arc_net_provider_packet_serializer_read_framework_state_input.connection_id', 'source_arc_net_provider_packet_serializer_read_framework_state_input.buffer_position', 'source_arc_net_provider_packet_serializer_read_framework_state_input.throw_at', 'source_arc_net_provider_packet_serializer_read_framework_state_input.throw_error', 'source_arc_net_provider_packet_serializer_read_framework_state_result.ops', 'source_arc_net_provider_packet_serializer_read_framework_state_result.result', 'source_arc_net_provider_packet_serializer_read_framework_state_result.error', 'source_arc_net_provider_packet_serializer_read_framework_state_result.final_position']


class C08ArcNetProviderPacketSerializerReadFrameworkTests(unittest.TestCase):
    def test_c08_arc_net_provider_packet_serializer_read_framework_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.PacketSerializer.readFramework(ByteBuffer)', ledger['N2894']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2894']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_packet_serializer_read_framework_state', ledger['N2894']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderPacketSerializerReadFrameworkProof', ledger['N2894']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_packet_serializer_read_framework_registration', 'test_all_c08_arc_net_provider_packet_serializer_read_framework_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_read_framework_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_read_framework']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2894']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_read_framework_state'))
        self.assertTrue(ledger['N2894']['deferred_exprs'])

    def test_all_c08_arc_net_provider_packet_serializer_read_framework_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_packet_serializer_read_framework_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2894']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_packet_serializer_read_framework_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_packet_serializer_read_framework_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_read_framework(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderPacketSerializerReadFrameworkProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_PACKET_SERIALIZER_READ_FRAMEWORK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
