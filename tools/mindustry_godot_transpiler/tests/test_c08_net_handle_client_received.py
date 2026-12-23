import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetHandleClientReceivedProof.gd'

PROOF_KEYS = ['allow_false_drops', 'stream_begin_registers', 'chunk_without_begin_throws', 'chunk_done_recurses', 'incremental_finish_keeps_current', 'priority_gate_dispatch', 'low_priority_dropped', 'normal_priority_queued']

EXPECTED_EXPRS = ['    public void handleClientReceived(Packet object){', '        if(!object.allow(false)){', '        object.handled();', '        if(object instanceof StreamBegin b){', '            streams.put(b.id, currentStream = new StreamBuilder(b, ((Streamable)Net.newPacket(b.type)).incremental()));', '            b.incrementalStream = currentStream.incrementalStream;', '            var listeners = clientListeners.get(StreamBegin.class);', '            if(listeners != null) listeners.get(object);', '        }else if(object instanceof StreamChunk c){', '            StreamBuilder builder = streams.get(c.id);', '            if(builder == null){', '                throw new RuntimeException("Received stream chunk without a StreamBegin beforehand!");', '            builder.add(c.data);', '            if(ui.loadfrag.showingProgress()){', '                ui.loadfrag.setProgress(builder.progress());', '                ui.loadfrag.snapProgress();', '            netClient.resetTimeout();', '            if(builder.isDone()){', '                streams.remove(builder.id);', '                if(!builder.incremental){', '                    handleClientReceived(builder.build());', '                    currentStream = null;', '                    builder.incrementalStream.finish();', '            int p = object.getPriority();', '            if(clientLoaded || p == Packet.priorityHigh){', '                if(clientListeners.get(object.getClass()) != null){', '                    clientListeners.get(object.getClass()).get(object);', '                    object.handleClient();', '            }else if(p != Packet.priorityLow){', '                packetQueue.add(object);']

INPUT_SYMBOLS = ['source_net_handle_client_received_state_input.packet', 'source_net_handle_client_received_state_input.client_loaded', 'source_net_handle_client_received_state_input.streams', 'source_net_handle_client_received_state_input.client_listeners', 'source_net_handle_client_received_state_input.packet_queue', 'source_net_handle_client_received_state_input.current_stream', 'source_net_handle_client_received_state_input.loadfrag_showing', 'source_net_handle_client_received_state_result.ops', 'source_net_handle_client_received_state_result.streams', 'source_net_handle_client_received_state_result.current_stream', 'source_net_handle_client_received_state_result.packet_queue', 'source_net_handle_client_received_state_result.thrown']


class C08NetHandleClientReceivedTests(unittest.TestCase):
    def test_c08_net_handle_client_received_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.handleClientReceived(Packet)', ledger['N2898']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2898']['source_symbols'])
        self.assertIn('SourceNetState.source_net_handle_client_received_state', ledger['N2898']['godot_owner'])
        self.assertIn('/root/C08NetHandleClientReceivedProof', ledger['N2898']['runtime_proof'])
        for name in ['test_c08_net_handle_client_received_registration', 'test_all_c08_net_handle_client_received_input_evidence_is_exact', 'test_handle_client_received_state', 'test_reference_graph_and_actual_c08_net_handle_client_received']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2898']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_handle_client_received_state'))
        self.assertTrue(ledger['N2898']['deferred_exprs'])
        self.assertTrue(any('StreamBuilder' in d for d in ledger['N2898']['deferred_exprs']))

    def test_all_c08_net_handle_client_received_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_handle_client_received_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2898']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_handle_client_received_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_handle_client_received_state(', state)
        self.assertLess(state.index('static func source_net_handle_server_state('), state.index('static func source_net_handle_client_received_state('))
        self.assertLess(state.index('static func source_net_handle_client_received_state('), state.index('static func source_net_handle_server_received_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_handle_client_received(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetHandleClientReceivedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_HANDLE_CLIENT_RECEIVED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
