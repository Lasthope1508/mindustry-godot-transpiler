import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetHandleServerReceivedProof.gd'

PROOF_KEYS = ['allow_false_drops', 'not_connected_drops', 'high_priority_bypasses', 'listener_dispatch', 'handle_server_fallback', 'validate_swallowed', 'wrapped_validate_swallowed', 'runtime_rethrown']

EXPECTED_EXPRS = ['    public void handleServerReceived(NetConnection connection, Packet object){', '        if(!object.allow(true)){', '            if(connection.hasConnected || object.getPriority() == Packet.priorityHigh){', '                object.handled();', '                if(serverListeners.get(object.getClass()) != null){', '                    serverListeners.get(object.getClass()).get(connection, object);', '                    object.handleServer(connection);', '        }catch(ValidateException e){', '            debug("Validation failed for \'@\': @", e.player, e.getMessage());', '        }catch(RuntimeException e){', '            if(e.getCause() instanceof ValidateException v){', '                debug("Validation failed for \'@\': @", v.player, v.getMessage());', '                throw e;']

INPUT_SYMBOLS = ['source_net_handle_server_received_state_input.connection', 'source_net_handle_server_received_state_input.packet', 'source_net_handle_server_received_state_input.server_listeners', 'source_net_handle_server_received_state_result.ops', 'source_net_handle_server_received_state_result.thrown']


class C08NetHandleServerReceivedTests(unittest.TestCase):
    def test_c08_net_handle_server_received_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.handleServerReceived(NetConnection,Packet)', ledger['N2898']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2898']['source_symbols'])
        self.assertIn('SourceNetState.source_net_handle_server_received_state', ledger['N2898']['godot_owner'])
        self.assertIn('/root/C08NetHandleServerReceivedProof', ledger['N2898']['runtime_proof'])
        for name in ['test_c08_net_handle_server_received_registration', 'test_all_c08_net_handle_server_received_input_evidence_is_exact', 'test_handle_server_received_state', 'test_reference_graph_and_actual_c08_net_handle_server_received']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2898']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_handle_server_received_state'))
        self.assertTrue(ledger['N2898']['deferred_exprs'])
        self.assertTrue(any('ValidateException' in d for d in ledger['N2898']['deferred_exprs']))

    def test_all_c08_net_handle_server_received_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_handle_server_received_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2898']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_handle_server_received_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_handle_server_received_state(', state)
        self.assertLess(state.index('static func source_net_handle_server_state('), state.index('static func source_net_handle_client_received_state('))
        self.assertLess(state.index('static func source_net_handle_client_received_state('), state.index('static func source_net_handle_server_received_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_handle_server_received(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetHandleServerReceivedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_HANDLE_SERVER_RECEIVED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
