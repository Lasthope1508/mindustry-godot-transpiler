import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderDiscoverServersProof.gd'

PROOF_KEYS = ['discover_args_3000_multicast', 'post_before_found_add', 'dedupe_same_address', 'dedupe_both_local_different_address', 'one_local_not_deduped', 'parse_error_printed_and_retry_succeeds', 'post_error_not_added_then_retry', 'done_posted_last_ping_elapsed']

EXPECTED_EXPRS = ['    public void discoverServers(Cons<Host> callback, Runnable done){', '        Seq<InetAddress> foundAddresses = new Seq<>();', '        client.discoverHosts(port, multicastGroup, multicastPort, 3000, packet -> {', '            synchronized(foundAddresses){', '                    if(foundAddresses.contains(address -> address.equals(packet.getAddress()) || (isLocal(address) && isLocal(packet.getAddress())))){', '                    Core.app.post(() -> callback.get(host));', '                    foundAddresses.add(packet.getAddress());', '        }, () -> Core.app.post(done));']

INPUT_SYMBOLS = ['source_arc_net_provider_discover_servers_state_input.callback', 'source_arc_net_provider_discover_servers_state_input.done', 'source_arc_net_provider_discover_servers_state_input.port', 'source_arc_net_provider_discover_servers_state_input.multicast_group', 'source_arc_net_provider_discover_servers_state_input.multicast_port', 'source_arc_net_provider_discover_servers_state_input.start_millis', 'source_arc_net_provider_discover_servers_state_input.packets', 'source_arc_net_provider_discover_servers_state_result.ops', 'source_arc_net_provider_discover_servers_state_result.found_addresses', 'source_arc_net_provider_discover_servers_state_result.posted_hosts', 'source_arc_net_provider_discover_servers_state_result.deduped_count', 'source_arc_net_provider_discover_servers_state_result.error_count']


class C08ArcNetProviderDiscoverServersTests(unittest.TestCase):
    def test_c08_arc_net_provider_discover_servers_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.discoverServers(Cons<Host>,Runnable)', ledger['N2904']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2904']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_discover_servers_state', ledger['N2904']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderDiscoverServersProof', ledger['N2904']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_discover_servers_registration', 'test_all_c08_arc_net_provider_discover_servers_input_evidence_is_exact', 'test_arc_net_provider_discover_servers_state', 'test_reference_graph_and_actual_c08_arc_net_provider_discover_servers']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2904']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_discover_servers_state'))
        self.assertTrue(ledger['N2904']['deferred_exprs'])
        self.assertTrue(any('readServerData' in d for d in ledger['N2904']['deferred_exprs']))

    def test_all_c08_arc_net_provider_discover_servers_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_discover_servers_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2904']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_discover_servers_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_discover_servers_state(', state)
        self.assertLess(state.index('static func source_arc_net_provider_ping_host_impl_state('), state.index('static func source_arc_net_provider_discover_servers_state('))
        self.assertLess(state.index('static func source_arc_net_provider_discover_servers_state('), state.index('static func source_arc_net_provider_dispose_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_discover_servers(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderDiscoverServersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_DISCOVER_SERVERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
