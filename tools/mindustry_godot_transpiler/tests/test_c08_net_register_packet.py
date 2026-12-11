import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetRegisterPacketProof.gd'

PROOF_KEYS = ['first_id_zero', 'second_id_one', 'provs_appended', 'classes_appended', 'map_written', 'duplicate_overwrites_map', 'duplicate_still_appends', 'id_is_int']

EXPECTED_EXPRS = ['public class Net{', '    public static <T extends Packet> int registerPacket(Prov<T> cons){', '        int id = packetProvs.size;', '        packetProvs.add(cons);', '        var t = cons.get();', '        packetClasses.add(t.getClass());', '        packetToId.put(t.getClass(), id);', '        return id;']

INPUT_SYMBOLS = ['source_net_register_packet_input.packet_provs', 'source_net_register_packet_input.packet_classes', 'source_net_register_packet_input.packet_to_id', 'source_net_register_packet_input.cons_token', 'source_net_register_packet_input.packet_class', 'source_net_register_packet_result.id', 'source_net_register_packet_result.packet_provs', 'source_net_register_packet_result.packet_classes', 'source_net_register_packet_result.packet_to_id']


class C08NetRegisterPacketTests(unittest.TestCase):
    def test_c08_net_register_packet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.registerPacket(Prov<T>)', ledger['N2698']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2698']['source_symbols'])
        self.assertIn('SourceNetState.source_net_register_packet_state', ledger['N2698']['godot_owner'])
        self.assertIn('/root/C08NetRegisterPacketProof', ledger['N2698']['runtime_proof'])
        for name in ['test_c08_net_register_packet_registration', 'test_all_c08_net_register_packet_input_evidence_is_exact', 'test_net_register_packet_state', 'test_reference_graph_and_actual_c08_net_register_packet']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2698']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_register_packet_state'))
        self.assertTrue(ledger['N2698']['deferred_exprs'])

    def test_all_c08_net_register_packet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_register_packet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2698']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_register_packet_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_net_register_packet_state(packet_provs: Array, packet_classes: Array, packet_to_id: Dictionary, cons_token: Variant, packet_class: String) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_net_register_packet_state'), state_text.index('static func source_net_get_packet_class_id_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_register_packet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetRegisterPacketProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_REGISTER_PACKET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
