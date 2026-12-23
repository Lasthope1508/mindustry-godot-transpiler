import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderSendClientProof.gd'

PROOF_KEYS = ['reliable_tcp', 'unreliable_udp', 'overflow_shown', 'underflow_shown', 'other_error_propagates', 'object_identity', 'no_error_null', 'fresh_ops_each_call']

EXPECTED_EXPRS = ['    public void sendClient(Object object, boolean reliable){', '                client.sendTCP(object);', '                client.sendUDP(object);', '        }catch(BufferOverflowException | BufferUnderflowException e){', '            net.showError(e);']

INPUT_SYMBOLS = ['source_arc_net_provider_send_client_state_input.object', 'source_arc_net_provider_send_client_state_input.reliable', 'source_arc_net_provider_send_client_state_input.send_error', 'source_arc_net_provider_send_client_state_result.ops', 'source_arc_net_provider_send_client_state_result.error', 'source_arc_net_provider_send_client_state_result.shown_error']


class C08ArcNetProviderSendClientTests(unittest.TestCase):
    def test_c08_arc_net_provider_send_client_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('N2893', ledger)
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2893']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_send_client_state', ledger['N2893']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderSendClientProof', ledger['N2893']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_send_client_registration', 'test_all_c08_arc_net_provider_send_client_input_evidence_is_exact', 'test_arc_net_provider_send_client_state', 'test_reference_graph_and_actual_c08_arc_net_provider_send_client']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2893']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_send_client_state'))
        self.assertTrue(ledger['N2893']['deferred_exprs'])
        self.assertTrue(any('showError' in d for d in ledger['N2893']['deferred_exprs']))

    def test_all_c08_arc_net_provider_send_client_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_send_client_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2893']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_send_client_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_send_client_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_send_client(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderSendClientProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_SEND_CLIENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
