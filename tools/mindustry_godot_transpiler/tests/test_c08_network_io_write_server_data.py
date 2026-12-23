import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIoWriteServerDataProof.gd'

PROOF_KEYS = ['headless_name_desc_selected', 'client_name_desc_empty', 'desc_off_empty', 'settings_fallbacks', 'byte_layout_exact', 'truncation_maxlens', 'mode_byte_and_port_short_wrap', 'null_legs_throw']

EXPECTED_EXPRS = ['    public static ByteBuffer writeServerData(){', '        String name = (headless ? Config.serverName.string() : player.name);', '        String description = headless && !Config.desc.string().equals("off") ? Config.desc.string() : "";', '        String map = state.map.name();', '        ByteBuffer buffer = ByteBuffer.allocate(500);', '        writeString(buffer, name, 100);', '        writeString(buffer, map, 64);', '        buffer.putInt(Core.settings.getInt("totalPlayers", Groups.player.size()));', '        buffer.putInt(state.wave);', '        buffer.putInt(Version.build);', '        writeString(buffer, Version.type);', '        buffer.put((byte)state.rules.mode().ordinal());', '        buffer.putInt(netServer.admins.getPlayerLimit());', '        writeString(buffer, description, 100);', '        writeString(buffer, state.rules.modeName == null ? "" : state.rules.modeName, 50);', '        buffer.putShort((short)Core.settings.getInt("port", port));', '        return buffer;']

INPUT_SYMBOLS = ['source_network_io_write_server_data_state_input.headless', 'source_network_io_write_server_data_state_input.server_name', 'source_network_io_write_server_data_state_input.player_name', 'source_network_io_write_server_data_state_input.desc', 'source_network_io_write_server_data_state_input.map_name', 'source_network_io_write_server_data_state_input.total_players_setting', 'source_network_io_write_server_data_state_input.player_count', 'source_network_io_write_server_data_state_input.wave', 'source_network_io_write_server_data_state_input.version_build', 'source_network_io_write_server_data_state_input.version_type', 'source_network_io_write_server_data_state_input.mode_ordinal', 'source_network_io_write_server_data_state_input.player_limit', 'source_network_io_write_server_data_state_input.mode_name', 'source_network_io_write_server_data_state_input.port_setting', 'source_network_io_write_server_data_state_input.default_port', 'source_network_io_write_server_data_state_result.bytes', 'source_network_io_write_server_data_state_result.capacity', 'source_network_io_write_server_data_state_result.position', 'source_network_io_write_server_data_state_result.name', 'source_network_io_write_server_data_state_result.description', 'source_network_io_write_server_data_state_result.error', 'source_network_io_write_server_data_state_result.stage']


class C08NetworkIoWriteServerDataTests(unittest.TestCase):
    def test_c08_network_io_write_server_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.writeServerData()', ledger['N2903']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2903']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_write_server_data_state', ledger['N2903']['godot_owner'])
        self.assertIn('/root/C08NetworkIoWriteServerDataProof', ledger['N2903']['runtime_proof'])
        for name in ['test_c08_network_io_write_server_data_registration', 'test_all_c08_network_io_write_server_data_input_evidence_is_exact', 'test_network_io_write_server_data_state', 'test_reference_graph_and_actual_c08_network_io_write_server_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2903']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_write_server_data_state'))
        self.assertTrue(ledger['N2903']['deferred_exprs'])
        self.assertTrue(any('owned' in d for d in ledger['N2903']['deferred_exprs']))

    def test_all_c08_network_io_write_server_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_write_server_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2903']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_write_server_data_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_write_server_data_state(', state)
        self.assertLess(state.index('static func source_network_io_load_assets_state('), state.index('static func source_network_io_write_server_data_state('))
        self.assertLess(state.index('static func source_network_io_write_server_data_state('), state.index('static func source_network_io_read_server_data_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_write_server_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIoWriteServerDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_WRITE_SERVER_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
