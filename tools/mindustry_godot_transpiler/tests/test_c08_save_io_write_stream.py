import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIoWriteStreamProof.gd'

PROOF_KEYS = ['fire_first', 'header_and_version_ops', 'ver_write_options', 'ok_completed_closed', 'throw_wrapped_runtime', 'throw_stops_later_ops', 'throw_still_closes', 'independent_calls']

EXPECTED_EXPRS = ['    public static void write(OutputStream os, SaveOptions options){', '        try(DataOutputStream stream = new DataOutputStream(os)){', '            Events.fire(new SaveWriteEvent());', '            SaveVersion ver = getVersion();', '            stream.write(header);', '            stream.writeInt(ver.version);', '            ver.write(stream, options);']

INPUT_SYMBOLS = ['source_save_io_write_stream_state_input.options', 'source_save_io_write_stream_state_input.version', 'source_save_io_write_stream_state_input.throws_at', 'source_save_io_write_stream_state_input.error', 'source_save_io_write_stream_state_result.ops', 'source_save_io_write_stream_state_result.version', 'source_save_io_write_stream_state_result.error', 'source_save_io_write_stream_state_result.cause', 'source_save_io_write_stream_state_result.wrapped', 'source_save_io_write_stream_state_result.thrown', 'source_save_io_write_stream_state_result.completed', 'source_save_io_write_stream_state_result.stream_closed']


class C08SaveIoWriteStreamTests(unittest.TestCase):
    def test_c08_save_io_write_stream_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.write(OutputStream, SaveOptions)', ledger['N2781']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2781']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_write_stream_state', ledger['N2781']['godot_owner'])
        self.assertIn('/root/C08SaveIoWriteStreamProof', ledger['N2781']['runtime_proof'])
        for name in ['test_c08_save_io_write_stream_registration', 'test_all_c08_save_io_write_stream_input_evidence_is_exact', 'test_save_io_write_stream_state', 'test_reference_graph_and_actual_c08_save_io_write_stream']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2781']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_io_write_stream_state'))
        self.assertTrue(ledger['N2781']['deferred_exprs'])

    def test_all_c08_save_io_write_stream_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_write_stream_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2781']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_write_stream_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_io_write_stream_state(', state)
        self.assertLess(state.index('static func source_save_io_write_state('), state.index('static func source_save_io_write_stream_state('))
        self.assertLess(state.index('static func source_save_io_write_stream_state('), state.index('static func source_save_io_load_name_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_write_stream(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIoWriteStreamProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_WRITE_STREAM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
