import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetGetPacketClassIdProof.gd'

PROOF_KEYS = [
    'get_packet_class_id_returns_id_for_known_class',
    'get_packet_class_id_minus_one_for_unknown_class',
    'get_packet_class_id_wraps_200_to_negative_56',
    'get_packet_class_id_is_int',
    'get_packet_class_id_returns_one_key_envelope',
    'get_packet_class_id_result_has_packet_class_id_key',
    'get_packet_class_id_deterministic',
    'get_packet_class_id_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static byte getPacketClassId(Class<?> c){',
    '        return (byte)packetToId.get(c, -1);',
    'public class Net{',
]


class C08NetGetPacketClassIdTests(unittest.TestCase):
    def test_c08_net_get_packet_class_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Net.getPacketClassId(Class) (Net.java:68-69) is one of
        # the eight bundled methods of N2614
        # (batch C8-27 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Net.getPacketClassId(Class)',
            ledger['N2614']['java_method'],
        )
        for symbol_name in [
                'source_net_get_packet_class_id_state_input.packet_class',
                'source_net_get_packet_class_id_state_input.id',
                'source_net_get_packet_class_id_state_result.packet_class_id',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2614']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_get_packet_class_id_state',
            ledger['N2614']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetGetPacketClassIdProof',
            ledger['N2614']['runtime_proof'],
        )
        for name in [
                'test_c08_net_get_packet_class_id_registration',
                'test_all_c08_net_get_packet_class_id_input_evidence_is_exact',
                'test_net_get_packet_class_id_state',
                'test_reference_graph_and_actual_c08_net_get_packet_class_id',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2614']['tests'])
        for symbol_name in [
                'source_net_get_packet_class_id_state_input.packet_class',
                'source_net_get_packet_class_id_state_input.id',
                'source_net_get_packet_class_id_state_result.packet_class_id',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_get_packet_class_id_state'))
        self.assertTrue(ledger['N2614']['deferred_exprs'])

    def test_all_c08_net_get_packet_class_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_net_get_packet_class_id_state_input.packet_class',
                'source_net_get_packet_class_id_state_input.id',
                'source_net_get_packet_class_id_state_result.packet_class_id',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_get_packet_class_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2614']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_get_packet_class_id_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # Net.getPacketClassId(Class) (Net.java:68-69):
        # the GD function follows the frame of the
        # C8-27 SLOT-A4 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_net_get_packet_class_id_state(packet_class: String, id: int) -> Dictionary:', gd_state)
        self.assertIn('var byte_id: int = id & 0xff', gd_state)
        self.assertIn('return {"packet_class_id": byte_id}', gd_state)
        self.assertLess(gd_state.index('static func source_net_server_invalid_state'), gd_state.index('static func source_net_get_packet_class_id_state'))
        self.assertLess(gd_state.index('static func source_net_get_packet_class_id_state'), gd_state.index('static func source_net_new_packet_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_get_packet_class_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetGetPacketClassIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_GET_PACKET_CLASS_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
