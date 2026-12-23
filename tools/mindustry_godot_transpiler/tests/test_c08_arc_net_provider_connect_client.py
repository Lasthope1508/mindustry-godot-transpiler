import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderConnectClientProof.gd'

PROOF_KEYS = ['reset_before_daemon', 'stop_then_daemon_then_connect_order', 'connect_5000_same_port_both_legs', 'success_after_connect', 'error_handled_when_connecting', 'error_swallowed_when_not_connecting', 'run_closed_selector_swallowed_other_handled', 'stop_error_skips_daemon_and_success']

EXPECTED_EXPRS = ['    public void connectClient(String ip, int port, Runnable success){', '        Threads.daemon(() -> {', '                client.stop();', '                Threads.daemon("Net Client", () -> {', '                        client.run();', '                        if(!(e instanceof ClosedSelectorException)) net.handleException(e);', '                client.connect(5000, ip, port, port);', '                success.run();', '                if(netClient.isConnecting()){', '                    net.handleException(e);']

INPUT_SYMBOLS = ['source_arc_net_provider_connect_client_state_input.ip', 'source_arc_net_provider_connect_client_state_input.port', 'source_arc_net_provider_connect_client_state_input.success', 'source_arc_net_provider_connect_client_state_input.throw_at', 'source_arc_net_provider_connect_client_state_input.error', 'source_arc_net_provider_connect_client_state_input.is_connecting', 'source_arc_net_provider_connect_client_state_input.run_error', 'source_arc_net_provider_connect_client_state_result.ops', 'source_arc_net_provider_connect_client_state_result.run_ops', 'source_arc_net_provider_connect_client_state_result.success_ran', 'source_arc_net_provider_connect_client_state_result.handled', 'source_arc_net_provider_connect_client_state_result.run_handled', 'source_arc_net_provider_connect_client_state_result.error']


class C08ArcNetProviderConnectClientTests(unittest.TestCase):
    def test_c08_arc_net_provider_connect_client_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.connectClient(String,int,Runnable)', ledger['N2904']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2904']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_connect_client_state', ledger['N2904']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderConnectClientProof', ledger['N2904']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_connect_client_registration', 'test_all_c08_arc_net_provider_connect_client_input_evidence_is_exact', 'test_arc_net_provider_connect_client_state', 'test_reference_graph_and_actual_c08_arc_net_provider_connect_client']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2904']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_connect_client_state'))
        self.assertTrue(ledger['N2904']['deferred_exprs'])
        self.assertTrue(any('ClosedSelectorException' in d for d in ledger['N2904']['deferred_exprs']))

    def test_all_c08_arc_net_provider_connect_client_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_connect_client_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2904']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_connect_client_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_connect_client_state(', state)
        self.assertLess(state.index('static func source_arc_net_provider_is_local_state('), state.index('static func source_arc_net_provider_connect_client_state('))
        self.assertLess(state.index('static func source_arc_net_provider_connect_client_state('), state.index('static func source_arc_net_provider_disconnect_client_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_connect_client(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderConnectClientProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_CONNECT_CLIENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
