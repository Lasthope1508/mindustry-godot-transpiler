import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientAddBinaryPacketHandlerProof.gd'

PROOF_KEYS = ['add_binary_packet_handler_new_type', 'add_binary_packet_handler_append_existing', 'add_binary_packet_handler_input_unmutated', 'add_binary_packet_handler_keeps_others', 'add_binary_packet_handler_order', 'add_binary_packet_handler_null_handler', 'add_binary_packet_handler_result_is_new', 'add_binary_packet_handler_one_key']

EXPECTED_EXPRS = ['    public void addBinaryPacketHandler(String type, Cons<byte[]> handler){', '        customBinaryPacketHandlers.get(type, Seq::new).add(handler);', 'public class NetClient implements ApplicationListener{']

INPUT_SYMBOLS = ['source_net_client_add_binary_packet_handler_input.custom_binary_packet_handlers', 'source_net_client_add_binary_packet_handler_input.type', 'source_net_client_add_binary_packet_handler_input.handler', 'source_net_client_add_binary_packet_handler_result.custom_binary_packet_handlers']


class C08NetClientAddBinaryPacketHandlerTests(unittest.TestCase):
    def test_c08_net_client_add_binary_packet_handler_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.addBinaryPacketHandler(String, Cons<byte[]>)', ledger['N2691']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2691']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_add_binary_packet_handler_state', ledger['N2691']['godot_owner'])
        self.assertIn('/root/C08NetClientAddBinaryPacketHandlerProof', ledger['N2691']['runtime_proof'])
        for name in ['test_c08_net_client_add_binary_packet_handler_registration', 'test_all_c08_net_client_add_binary_packet_handler_input_evidence_is_exact', 'test_net_client_add_binary_packet_handler_state', 'test_reference_graph_and_actual_c08_net_client_add_binary_packet_handler']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2691']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_add_binary_packet_handler_state'))
        self.assertTrue(ledger['N2691']['deferred_exprs'])

    def test_all_c08_net_client_add_binary_packet_handler_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_add_binary_packet_handler_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2691']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_add_binary_packet_handler_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_get_packet_handlers_state('), state_text.index('static func source_net_client_add_binary_packet_handler_state('))
        self.assertIn('static func source_net_client_add_binary_packet_handler_state(custom_binary_packet_handlers: Dictionary, type: String, handler: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_add_binary_packet_handler(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientAddBinaryPacketHandlerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_ADD_BINARY_PACKET_HANDLER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
