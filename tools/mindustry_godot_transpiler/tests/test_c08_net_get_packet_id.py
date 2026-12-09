import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetGetPacketIdProof.gd'

PROOF_KEYS = ['get_packet_id_found', 'get_packet_id_missing_is_minus_one', 'get_packet_id_zero', 'get_packet_id_empty_map_is_minus_one', 'get_packet_id_one_key_envelope', 'get_packet_id_result_is_int', 'get_packet_id_deterministic', 'get_packet_id_stateless_across_calls']

EXPECTED_EXPRS = ['    public static byte getPacketId(Packet packet){', '        int id = packetToId.get(packet.getClass(), -1);', '        if(id == -1) throw new ArcRuntimeException("Unknown packet type: " + packet.getClass());', '        return (byte)id;', 'public class Net{']


class C08NetGetPacketIdTests(unittest.TestCase):
    def test_c08_net_get_packet_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Net.getPacketId(Packet) (net/Net.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Net.getPacketId(Packet)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_net_get_packet_id_state_input.packet_class_name', 'source_net_get_packet_id_state_input.packet_to_id', 'source_net_get_packet_id_state_result.packet_id']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_get_packet_id_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetGetPacketIdProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_net_get_packet_id_registration', 'test_all_c08_net_get_packet_id_input_evidence_is_exact', 'test_net_get_packet_id_state', 'test_reference_graph_and_actual_c08_net_get_packet_id']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_net_get_packet_id_state_input.packet_class_name', 'source_net_get_packet_id_state_input.packet_to_id', 'source_net_get_packet_id_state_result.packet_id']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_get_packet_id_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_net_get_packet_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_net_get_packet_id_state_input.packet_class_name', 'source_net_get_packet_id_state_input.packet_to_id', 'source_net_get_packet_id_state_result.packet_id']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_get_packet_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_get_packet_id_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Net.getPacketId(Packet) (net/Net.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_net_get_packet_id_state(packet_class_name: String, packet_to_id: Dictionary) -> Dictionary:', state_text)
        self.assertIn('return {"packet_id": packet_to_id.get(packet_class_name, -1)}', state_text)
        self.assertLess(state_text.index('static func source_net_get_packet_class_id_state'), state_text.index('static func source_net_get_packet_id_state'))
        self.assertLess(state_text.index('static func source_net_get_packet_id_state'), state_text.index('static func source_net_new_packet_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_get_packet_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetGetPacketIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_GET_PACKET_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
