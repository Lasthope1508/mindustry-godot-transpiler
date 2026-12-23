import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderPingHostImplProof.gd'

PROOF_KEYS = ['packet_bytes_and_length', 'timeout_2000_after_send', 'ping_millis_delta', 'host_port_overwritten', 'socket_closed_on_success', 'socket_closed_on_receive_error', 'send_error_propagates_no_receive', 'read_error_propagates']

EXPECTED_EXPRS = ['    private Host pingHostImpl(String address, int port) throws IOException{', '        try(DatagramSocket socket = new DatagramSocket()){', '            long time = Time.millis();', '            socket.send(new DatagramPacket(new byte[]{-2, 1}, 2, InetAddress.getByName(address), port));', '            socket.setSoTimeout(2000);', '            DatagramPacket packet = packetSupplier.get();', '            socket.receive(packet);', '            ByteBuffer buffer = ByteBuffer.wrap(packet.getData());', '            Host host = NetworkIO.readServerData((int)Time.timeSinceMillis(time), packet.getAddress().getHostAddress(), buffer);', '            host.port = port;', '            return host;']

INPUT_SYMBOLS = ['source_arc_net_provider_ping_host_impl_state_input.address', 'source_arc_net_provider_ping_host_impl_state_input.port', 'source_arc_net_provider_ping_host_impl_state_input.start_millis', 'source_arc_net_provider_ping_host_impl_state_input.end_millis', 'source_arc_net_provider_ping_host_impl_state_input.packet_data', 'source_arc_net_provider_ping_host_impl_state_input.packet_address', 'source_arc_net_provider_ping_host_impl_state_input.read_result', 'source_arc_net_provider_ping_host_impl_state_input.throw_at', 'source_arc_net_provider_ping_host_impl_state_result.ops', 'source_arc_net_provider_ping_host_impl_state_result.host', 'source_arc_net_provider_ping_host_impl_state_result.error', 'source_arc_net_provider_ping_host_impl_state_result.socket_closed', 'source_arc_net_provider_ping_host_impl_state_result.ping_millis']


class C08ArcNetProviderPingHostImplTests(unittest.TestCase):
    def test_c08_arc_net_provider_ping_host_impl_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.pingHostImpl(String,int)', ledger['N2899']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2899']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_ping_host_impl_state', ledger['N2899']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderPingHostImplProof', ledger['N2899']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_ping_host_impl_registration', 'test_all_c08_arc_net_provider_ping_host_impl_input_evidence_is_exact', 'test_arc_net_provider_ping_host_impl_state', 'test_reference_graph_and_actual_c08_arc_net_provider_ping_host_impl']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2899']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_ping_host_impl_state'))
        self.assertTrue(ledger['N2899']['deferred_exprs'])
        self.assertTrue(any('readServerData' in d for d in ledger['N2899']['deferred_exprs']))

    def test_all_c08_arc_net_provider_ping_host_impl_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_ping_host_impl_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2899']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_ping_host_impl_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_ping_host_impl_state(', state)
        self.assertLess(state.index('static func source_arc_net_provider_ping_host_state('), state.index('static func source_arc_net_provider_ping_host_impl_state('))
        self.assertLess(state.index('static func source_arc_net_provider_ping_host_impl_state('), state.index('static func source_arc_net_provider_dispose_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_ping_host_impl(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderPingHostImplProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_PING_HOST_IMPL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
