import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetHandleClientProof.gd'

PROOF_KEYS = ['handle_client_new_type', 'handle_client_overwrite', 'handle_client_input_unmutated', 'handle_client_keeps_others', 'handle_client_null_listener', 'handle_client_result_is_new', 'handle_client_one_key', 'handle_client_listener_identity']

EXPECTED_EXPRS = ['    public <T> void handleClient(Class<T> type, Cons<T> listener){', '        clientListeners.put(type, listener);', 'public class Net{']

INPUT_SYMBOLS = ['source_net_handle_client_input.client_listeners', 'source_net_handle_client_input.type', 'source_net_handle_client_input.listener', 'source_net_handle_client_result.client_listeners']


class C08NetHandleClientTests(unittest.TestCase):
    def test_c08_net_handle_client_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.handleClient(Class, Cons)', ledger['N2694']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2694']['source_symbols'])
        self.assertIn('SourceNetState.source_net_handle_client_state', ledger['N2694']['godot_owner'])
        self.assertIn('/root/C08NetHandleClientProof', ledger['N2694']['runtime_proof'])
        for name in ['test_c08_net_handle_client_registration', 'test_all_c08_net_handle_client_input_evidence_is_exact', 'test_net_handle_client_state', 'test_reference_graph_and_actual_c08_net_handle_client']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2694']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_handle_client_state'))
        self.assertTrue(ledger['N2694']['deferred_exprs'])

    def test_all_c08_net_handle_client_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_handle_client_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2694']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_handle_client_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_net_handle_client_state(client_listeners: Dictionary, type: String, listener: Variant) -> Dictionary:', state_text)
        self.assertLess(state_text.index('source_packet_read_length_state'), state_text.index('source_net_handle_client_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_handle_client(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetHandleClientProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_HANDLE_CLIENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
