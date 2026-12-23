import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIoReadServerDataProof.gd'

PROOF_KEYS = ['roundtrip_fields', 'mode_clamp_high', 'mode_negative_throws', 'port_zero_fallback_vars', 'port_negative_kept', 'mode_name_empty_null', 'underflow_throws', 'length_unsigned_byte']

EXPECTED_EXPRS = ['    public static Host readServerData(int ping, String hostAddress, ByteBuffer buffer){', '        String host = readString(buffer);', '        String map = readString(buffer);', '        int players = buffer.getInt();', '        int wave = buffer.getInt();', '        int version = buffer.getInt();', '        String vertype = readString(buffer);', '        byte mode = buffer.get();', '        Gamemode gamemode = Gamemode.all[mode < Gamemode.all.length ? mode : 0];', '        int limit = buffer.getInt();', '        String description = readString(buffer);', '        String modeName = readString(buffer);', '        short port = buffer.getShort();', '        int hostPort = port != 0 ? port : Vars.port;', '        return new Host(ping, host, hostAddress, hostPort, map, wave, players, version, vertype, gamemode, limit, description, modeName.isEmpty() ? null : modeName);']

INPUT_SYMBOLS = ['source_network_io_read_server_data_state_input.ping', 'source_network_io_read_server_data_state_input.host_address', 'source_network_io_read_server_data_state_input.buffer', 'source_network_io_read_server_data_state_input.vars_port', 'source_network_io_read_server_data_state_input.gamemode_names', 'source_network_io_read_server_data_state_result.host', 'source_network_io_read_server_data_state_result.position', 'source_network_io_read_server_data_state_result.mode', 'source_network_io_read_server_data_state_result.error', 'source_network_io_read_server_data_state_result.stage']


class C08NetworkIoReadServerDataTests(unittest.TestCase):
    def test_c08_network_io_read_server_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.readServerData(int,String,ByteBuffer)', ledger['N2903']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2903']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_read_server_data_state', ledger['N2903']['godot_owner'])
        self.assertIn('/root/C08NetworkIoReadServerDataProof', ledger['N2903']['runtime_proof'])
        for name in ['test_c08_network_io_read_server_data_registration', 'test_all_c08_network_io_read_server_data_input_evidence_is_exact', 'test_network_io_read_server_data_state', 'test_reference_graph_and_actual_c08_network_io_read_server_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2903']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_read_server_data_state'))
        self.assertTrue(ledger['N2903']['deferred_exprs'])
        self.assertTrue(any('owned' in d for d in ledger['N2903']['deferred_exprs']))

    def test_all_c08_network_io_read_server_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_read_server_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2903']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_read_server_data_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_read_server_data_state(', state)
        self.assertLess(state.index('static func source_network_io_write_server_data_state('), state.index('static func source_network_io_read_server_data_state('))
        self.assertLess(state.index('static func source_network_io_read_server_data_state('), state.index('static func source_network_io_write_string_maxlen_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_read_server_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIoReadServerDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_READ_SERVER_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
