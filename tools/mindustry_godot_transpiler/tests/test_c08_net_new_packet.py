import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetNewPacketProof.gd'

PROOF_KEYS = [
    'new_packet_type_for_id_one',
    'new_packet_wraps_large_id',
    'new_packet_wraps_negative_id',
    'new_packet_packet_is_dictionary',
    'new_packet_returns_one_key_envelope',
    'new_packet_packet_has_type_key',
    'new_packet_deterministic',
    'new_packet_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static <T extends Packet> T newPacket(byte id){',
    '        return ((Prov<T>)packetProvs.get(id & 0xff)).get();',
    'public class Net{',
]


class C08NetNewPacketTests(unittest.TestCase):
    def test_c08_net_new_packet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Net.newPacket(byte) (Net.java:78-79) is one of
        # the eight bundled methods of N2614
        # (batch C8-27 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Net.newPacket(byte)',
            ledger['N2614']['java_method'],
        )
        for symbol_name in [
                'source_net_new_packet_state_input.packet_id',
                'source_net_new_packet_state_input.packet_types',
                'source_net_new_packet_state_result.packet',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2614']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_new_packet_state',
            ledger['N2614']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetNewPacketProof',
            ledger['N2614']['runtime_proof'],
        )
        for name in [
                'test_c08_net_new_packet_registration',
                'test_all_c08_net_new_packet_input_evidence_is_exact',
                'test_net_new_packet_state',
                'test_reference_graph_and_actual_c08_net_new_packet',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2614']['tests'])
        for symbol_name in [
                'source_net_new_packet_state_input.packet_id',
                'source_net_new_packet_state_input.packet_types',
                'source_net_new_packet_state_result.packet',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_new_packet_state'))
        self.assertTrue(ledger['N2614']['deferred_exprs'])

    def test_all_c08_net_new_packet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_net_new_packet_state_input.packet_id',
                'source_net_new_packet_state_input.packet_types',
                'source_net_new_packet_state_result.packet',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_new_packet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2614']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_new_packet_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # Net.newPacket(byte) (Net.java:78-79):
        # the GD function follows the frame of the
        # C8-27 SLOT-A4 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_net_new_packet_state(packet_id: int, packet_types: Array) -> Dictionary:', gd_state)
        self.assertIn('return {"packet": {"type": packet_types[packet_id & 0xff]}}', gd_state)
        self.assertLess(gd_state.index('static func source_net_get_packet_class_id_state'), gd_state.index('static func source_net_new_packet_state'))
        self.assertLess(gd_state.index('static func source_net_new_packet_state'), gd_state.index('static func source_net_active_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_new_packet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetNewPacketProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_NEW_PACKET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
