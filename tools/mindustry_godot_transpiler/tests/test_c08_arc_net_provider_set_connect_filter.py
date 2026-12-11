import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderSetConnectFilterProof.gd'

PROOF_KEYS = ['anp_set_filter_identity', 'anp_set_filter_null', 'anp_set_filter_dispatch', 'anp_set_filter_two_keys', 'anp_set_filter_string_token', 'anp_set_filter_unmutated', 'anp_set_filter_bool_token', 'anp_set_filter_int_token']

EXPECTED_EXPRS = ['    public void setConnectFilter(Server.ServerConnectFilter connectFilter){', '        server.setConnectFilter(connectFilter);', 'public class ArcNetProvider implements NetProvider{']

INPUT_SYMBOLS = ['source_arc_net_provider_set_connect_filter_input.connect_filter', 'source_arc_net_provider_set_connect_filter_result.connect_filter', 'source_arc_net_provider_set_connect_filter_result.dispatch']


class C08ArcNetProviderSetConnectFilterTests(unittest.TestCase):
    def test_c08_arc_net_provider_set_connect_filter_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ArcNetProvider.setConnectFilter(ServerConnectFilter)', ledger['N2694']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2694']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_set_connect_filter_state', ledger['N2694']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderSetConnectFilterProof', ledger['N2694']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_set_connect_filter_registration', 'test_all_c08_arc_net_provider_set_connect_filter_input_evidence_is_exact', 'test_arc_net_provider_set_connect_filter_state', 'test_reference_graph_and_actual_c08_arc_net_provider_set_connect_filter']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2694']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_set_connect_filter_state'))
        self.assertTrue(ledger['N2694']['deferred_exprs'])

    def test_all_c08_arc_net_provider_set_connect_filter_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_set_connect_filter_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2694']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_set_connect_filter_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_arc_net_provider_set_connect_filter_state(connect_filter: Variant) -> Dictionary:', state_text)
        self.assertLess(state_text.index('source_net_handle_server_state'), state_text.index('source_arc_net_provider_set_connect_filter_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_set_connect_filter(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderSetConnectFilterProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_SET_CONNECT_FILTER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
