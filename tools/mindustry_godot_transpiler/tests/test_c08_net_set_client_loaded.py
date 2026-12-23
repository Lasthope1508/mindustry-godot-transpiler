import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetSetClientLoadedProof.gd'

PROOF_KEYS = ['loaded_handles_all', 'handle_order', 'clear_after_handle', 'unloaded_drops_queue', 'queue_empty_after', 'client_loaded_flag', 'empty_queue_loaded', 'handled_count']

EXPECTED_EXPRS = ['    public void setClientLoaded(boolean loaded){', '        clientLoaded = loaded;', '        if(loaded){', '            //handle all packets that were skipped while loading', '            for(int i = 0; i < packetQueue.size; i++){', '                handleClientReceived(packetQueue.get(i));', '        //clear inbound packet queue', '        packetQueue.clear();']

INPUT_SYMBOLS = ['source_net_set_client_loaded_state_input.loaded', 'source_net_set_client_loaded_state_input.packet_queue', 'source_net_set_client_loaded_state_result.client_loaded', 'source_net_set_client_loaded_state_result.ops', 'source_net_set_client_loaded_state_result.packet_queue', 'source_net_set_client_loaded_state_result.handled_count']


class C08NetSetClientLoadedTests(unittest.TestCase):
    def test_c08_net_set_client_loaded_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.setClientLoaded(boolean)', ledger['N2892']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2892']['source_symbols'])
        self.assertIn('SourceNetState.source_net_set_client_loaded_state', ledger['N2892']['godot_owner'])
        self.assertIn('/root/C08NetSetClientLoadedProof', ledger['N2892']['runtime_proof'])
        for name in ['test_c08_net_set_client_loaded_registration', 'test_all_c08_net_set_client_loaded_input_evidence_is_exact', 'test_net_set_client_loaded_state', 'test_reference_graph_and_actual_c08_net_set_client_loaded']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2892']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_set_client_loaded_state'))
        self.assertTrue(ledger['N2892']['deferred_exprs'])
        self.assertTrue(any('packetQueue' in d for d in ledger['N2892']['deferred_exprs']))

    def test_all_c08_net_set_client_loaded_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_set_client_loaded_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2892']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_set_client_loaded_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_set_client_loaded_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_set_client_loaded(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetSetClientLoadedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SET_CLIENT_LOADED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
