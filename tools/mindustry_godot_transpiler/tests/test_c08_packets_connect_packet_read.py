import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PacketsConnectPacketReadProof.gd'

PROOF_KEYS = ['fields_assigned', 'ops_order_no_crc_read', 'uuid_base64_of_16', 'mobile_exactly_one', 'mods_read_in_order', 'zero_mods', 'negative_total_mods_throws', 'fields_kept_on_throw']

EXPECTED_EXPRS = ['            version = buffer.i();', '            versionType = TypeIO.readString(buffer);', '            name = TypeIO.readString(buffer);', '            locale = TypeIO.readString(buffer);', '            usid = TypeIO.readString(buffer);', '            byte[] idbytes =  buffer.b(16);', '            uuid = new String(Base64Coder.encode(idbytes));', '            mobile = buffer.b() == 1;', '            color = buffer.i();', '            int totalMods = buffer.b();', '            mods = new Seq<>(totalMods);', '            for(int i = 0; i < totalMods; i++){', '                mods.add(TypeIO.readString(buffer));']

INPUT_SYMBOLS = ['source_packets_connect_packet_read_state_input.version_value', 'source_packets_connect_packet_read_state_input.version_type', 'source_packets_connect_packet_read_state_input.name', 'source_packets_connect_packet_read_state_input.locale', 'source_packets_connect_packet_read_state_input.usid', 'source_packets_connect_packet_read_state_input.id_bytes', 'source_packets_connect_packet_read_state_input.mobile_byte', 'source_packets_connect_packet_read_state_input.color_value', 'source_packets_connect_packet_read_state_input.total_mods', 'source_packets_connect_packet_read_state_input.mod_strings', 'source_packets_connect_packet_read_state_result.ops', 'source_packets_connect_packet_read_state_result.version', 'source_packets_connect_packet_read_state_result.version_type', 'source_packets_connect_packet_read_state_result.name', 'source_packets_connect_packet_read_state_result.locale', 'source_packets_connect_packet_read_state_result.usid', 'source_packets_connect_packet_read_state_result.uuid', 'source_packets_connect_packet_read_state_result.mobile', 'source_packets_connect_packet_read_state_result.color', 'source_packets_connect_packet_read_state_result.mods', 'source_packets_connect_packet_read_state_result.error']


class C08PacketsConnectPacketReadTests(unittest.TestCase):
    def test_c08_packets_connect_packet_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Packets.ConnectPacket.read(Reads)', ledger['N2889']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2889']['source_symbols'])
        self.assertIn('SourceNetState.source_packets_connect_packet_read_state', ledger['N2889']['godot_owner'])
        self.assertIn('/root/C08PacketsConnectPacketReadProof', ledger['N2889']['runtime_proof'])
        for name in ['test_c08_packets_connect_packet_read_registration', 'test_all_c08_packets_connect_packet_read_input_evidence_is_exact', 'test_packets_connect_packet_read_state', 'test_reference_graph_and_actual_c08_packets_connect_packet_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2889']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_packets_connect_packet_read_state'))
        self.assertTrue(ledger['N2889']['deferred_exprs'])

    def test_all_c08_packets_connect_packet_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_packets_connect_packet_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Packets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2889']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_packets_connect_packet_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_packets_connect_packet_read_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_packets_connect_packet_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PacketsConnectPacketReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PACKETS_CONNECT_PACKET_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
