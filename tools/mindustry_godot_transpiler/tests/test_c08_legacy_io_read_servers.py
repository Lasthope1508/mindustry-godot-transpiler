import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LegacyIOReadServersProof.gd'

PROOF_KEYS = ['servers_read_in_order', 'type_name_utf_discarded', 'zero_length_skips_utf', 'negative_length_skips_utf', 'throw_keeps_partial_servers', 'throw_prints_stack_trace', 'get_bytes_throw_returns_empty', 'ops_order']

EXPECTED_EXPRS = ['    public static Seq<Server> readServers(){', '        Seq<Server> arr = new Seq<>();', '            byte[] bytes = Core.settings.getBytes("server-list");', '            int length = stream.readInt();', '            if(length > 0){', '                    server.ip = stream.readUTF();', '                    server.port = stream.readInt();', '        return arr;']

INPUT_SYMBOLS = ['source_legacy_io_read_servers_state_input.length', 'source_legacy_io_read_servers_state_input.entries', 'source_legacy_io_read_servers_state_input.throws_at', 'source_legacy_io_read_servers_state_input.error', 'source_legacy_io_read_servers_state_result.ops', 'source_legacy_io_read_servers_state_result.result', 'source_legacy_io_read_servers_state_result.printed']


class C08LegacyIoReadServersTests(unittest.TestCase):
    def test_c08_legacy_io_read_servers_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('LegacyIO.readServers()', ledger['N2819']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2819']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_legacy_io_read_servers_state', ledger['N2819']['godot_owner'])
        self.assertIn('/root/C08LegacyIOReadServersProof', ledger['N2819']['runtime_proof'])
        for name in ['test_c08_legacy_io_read_servers_registration', 'test_all_c08_legacy_io_read_servers_input_evidence_is_exact', 'test_legacy_io_read_servers_state', 'test_reference_graph_and_actual_c08_legacy_io_read_servers']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2819']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_legacy_io_read_servers_state'))
        self.assertTrue(ledger['N2819']['deferred_exprs'])

    def test_all_c08_legacy_io_read_servers_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_legacy_io_read_servers_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/LegacyIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2819']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_legacy_io_read_servers_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_legacy_io_read_servers_state(', state)
        self.assertLess(state.index('static func source_save_preview_loader_load_async_state('), state.index('static func source_legacy_io_read_servers_state('))
        self.assertLess(state.index('static func source_legacy_io_read_servers_state('), state.index('static func source_legacy_region_save_version_read_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_legacy_io_read_servers(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LegacyIOReadServersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LEGACY_IO_READ_SERVERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
