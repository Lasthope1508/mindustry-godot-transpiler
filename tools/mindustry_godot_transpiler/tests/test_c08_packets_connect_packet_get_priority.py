import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PacketsConnectPacketGetPriorityProof.gd'

PROOF_KEYS = ['key_1', 'key_2', 'key_3', 'key_4', 'key_5', 'key_6', 'key_7', 'key_8']

EXPECTED_EXPRS = ['    public static class ConnectPacket extends Packet{']

INPUT_SYMBOLS = ['source_packets_connect_packet_get_priority_state_result.priority']


class C08PacketsConnectPacketGetPriorityTests(unittest.TestCase):
    def test_c08_packets_connect_packet_get_priority_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Packets.ConnectPacket.getPriority()', ledger['N2867']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2867']['source_symbols'])
        self.assertIn('SourceNetState.source_packets_connect_packet_get_priority_state', ledger['N2867']['godot_owner'])
        self.assertIn('/root/C08PacketsConnectPacketGetPriorityProof', ledger['N2867']['runtime_proof'])
        for name in ['test_c08_packets_connect_packet_get_priority_registration', 'test_all_c08_packets_connect_packet_get_priority_input_evidence_is_exact', 'test_packets_connect_packet_get_priority_state', 'test_reference_graph_and_actual_c08_packets_connect_packet_get_priority']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2867']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_packets_connect_packet_get_priority_state'))
        self.assertTrue(ledger['N2867']['deferred_exprs'])

    def test_all_c08_packets_connect_packet_get_priority_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_packets_connect_packet_get_priority_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Packets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2867']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_packets_connect_packet_get_priority_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_packets_connect_packet_get_priority_state(', state)
        self.assertLess(state.index('static func source_packets_stream_chunk_allow_state('), state.index('static func source_packets_connect_packet_get_priority_state('))
        self.assertLess(state.index('static func source_packets_connect_packet_get_priority_state('), state.index('static func source_net_client_is_connecting_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_packets_connect_packet_get_priority(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PacketsConnectPacketGetPriorityProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PACKETS_CONNECT_PACKET_GET_PRIORITY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
