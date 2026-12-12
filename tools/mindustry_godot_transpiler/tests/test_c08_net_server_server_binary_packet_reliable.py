import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerServerBinaryPacketReliableProof.gd'

PROOF_KEYS = ['visited_order', 'player_and_bytes', 'missing_type_empty', 'empty_list_found', 'other_type_untouched', 'registry_not_mutated', 'null_player_and_contents', 'visited_is_copy']

EXPECTED_EXPRS = ['    public static void serverBinaryPacketReliable(Player player, String type, byte[] contents){', '        if(netServer.customBinaryPacketHandlers.containsKey(type)){', '            for(var c : netServer.customBinaryPacketHandlers.get(type)){', '                c.get(player, contents);']

INPUT_SYMBOLS = ['source_net_server_server_binary_packet_reliable_input.custom_binary_packet_handlers', 'source_net_server_server_binary_packet_reliable_input.player', 'source_net_server_server_binary_packet_reliable_input.type', 'source_net_server_server_binary_packet_reliable_input.contents', 'source_net_server_server_binary_packet_reliable_result.visited', 'source_net_server_server_binary_packet_reliable_result.handlers_found', 'source_net_server_server_binary_packet_reliable_result.player', 'source_net_server_server_binary_packet_reliable_result.contents']


class C08NetServerServerBinaryPacketReliableTests(unittest.TestCase):
    def test_c08_net_server_server_binary_packet_reliable_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.serverBinaryPacketReliable(Player, String, byte[])', ledger['N2733']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2733']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_server_binary_packet_reliable_state', ledger['N2733']['godot_owner'])
        self.assertIn('/root/C08NetServerServerBinaryPacketReliableProof', ledger['N2733']['runtime_proof'])
        for name in ['test_c08_net_server_server_binary_packet_reliable_registration', 'test_all_c08_net_server_server_binary_packet_reliable_input_evidence_is_exact', 'test_net_server_server_binary_packet_reliable_state', 'test_reference_graph_and_actual_c08_net_server_server_binary_packet_reliable']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2733']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_server_binary_packet_reliable_state'))
        self.assertTrue(ledger['N2733']['deferred_exprs'])

    def test_all_c08_net_server_server_binary_packet_reliable_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_server_binary_packet_reliable_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2733']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_server_binary_packet_reliable_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_server_packet_unreliable_state('), state_text.index('static func source_net_server_server_binary_packet_reliable_state('))
        self.assertLess(state_text.index('static func source_net_server_server_binary_packet_reliable_state('), state_text.index('static func source_net_server_server_binary_packet_unreliable_state('))
        self.assertIn('static func source_net_server_server_binary_packet_reliable_state(custom_binary_packet_handlers: Dictionary, player: Variant, type: String, contents: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_server_binary_packet_reliable(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerServerBinaryPacketReliableProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_SERVER_BINARY_PACKET_RELIABLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
