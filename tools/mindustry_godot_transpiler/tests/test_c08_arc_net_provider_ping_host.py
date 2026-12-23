import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderPingHostProof.gd'

PROOF_KEYS = ['direct_success_posts_valid', 'direct_success_no_srv', 'wrong_port_no_srv_invalid_original', 'srv_first_record_success_returns', 'srv_record_fail_then_success', 'srv_all_fail_invalid_original_error', 'srv_query_name_prefixed', 'callbacks_posted_once']

EXPECTED_EXPRS = ['    public void pingHost(String address, int port, Cons<Host> valid, Cons<Exception> invalid){', '            var host = pingHostImpl(address, port);', '            Core.app.post(() -> valid.get(host));', '            if(port == Vars.port){', '                for(var record : ArcDns.getSrvRecords("_mindustry._tcp." + address)){', '                        var host = pingHostImpl(record.target, record.port);', '            Core.app.post(() -> invalid.get(e));']

INPUT_SYMBOLS = ['source_arc_net_provider_ping_host_state_input.address', 'source_arc_net_provider_ping_host_state_input.port', 'source_arc_net_provider_ping_host_state_input.vars_port', 'source_arc_net_provider_ping_host_state_input.direct', 'source_arc_net_provider_ping_host_state_input.srv_records', 'source_arc_net_provider_ping_host_state_input.valid', 'source_arc_net_provider_ping_host_state_input.invalid', 'source_arc_net_provider_ping_host_state_result.ops', 'source_arc_net_provider_ping_host_state_result.posted', 'source_arc_net_provider_ping_host_state_result.host', 'source_arc_net_provider_ping_host_state_result.error']


class C08ArcNetProviderPingHostTests(unittest.TestCase):
    def test_c08_arc_net_provider_ping_host_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.pingHost(String,int,Cons<Host>,Cons<Exception>)', ledger['N2899']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2899']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_ping_host_state', ledger['N2899']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderPingHostProof', ledger['N2899']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_ping_host_registration', 'test_all_c08_arc_net_provider_ping_host_input_evidence_is_exact', 'test_arc_net_provider_ping_host_state', 'test_reference_graph_and_actual_c08_arc_net_provider_ping_host']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2899']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_ping_host_state'))
        self.assertTrue(ledger['N2899']['deferred_exprs'])
        self.assertTrue(any('SRV' in d for d in ledger['N2899']['deferred_exprs']))

    def test_all_c08_arc_net_provider_ping_host_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_ping_host_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2899']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_ping_host_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_ping_host_state(', state)
        self.assertLess(state.index('static func source_arc_net_provider_send_client_state('), state.index('static func source_arc_net_provider_ping_host_state('))
        self.assertLess(state.index('static func source_arc_net_provider_ping_host_state('), state.index('static func source_arc_net_provider_ping_host_impl_state('))
        self.assertLess(state.index('static func source_arc_net_provider_ping_host_impl_state('), state.index('static func source_arc_net_provider_dispose_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_ping_host(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderPingHostProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_PING_HOST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
