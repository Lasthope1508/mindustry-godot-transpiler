import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOWriteOptionsProof.gd'

PROOF_KEYS = ['stream_kind', 'append_false', 'buffer_size_8192', 'delegate_named', 'options_identity', 'file_echoed', 'throw_passthrough', 'success_no_error']

EXPECTED_EXPRS = ['    public static void write(Fi file, SaveOptions options){', '        write(new FastDeflaterOutputStream(file.write(false, bufferSize)), options);']

INPUT_SYMBOLS = ['source_save_io_write_options_state_input.file_path', 'source_save_io_write_options_state_input.options', 'source_save_io_write_options_state_input.write_throws', 'source_save_io_write_options_state_input.write_error', 'source_save_io_write_options_state_result.file', 'source_save_io_write_options_state_result.options', 'source_save_io_write_options_state_result.stream_kind', 'source_save_io_write_options_state_result.append', 'source_save_io_write_options_state_result.buffer_size', 'source_save_io_write_options_state_result.delegate', 'source_save_io_write_options_state_result.throws', 'source_save_io_write_options_state_result.error']


class C08SaveIoWriteOptionsTests(unittest.TestCase):
    def test_c08_save_io_write_options_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.write(Fi, SaveOptions)', ledger['N2735']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2735']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_write_options_state', ledger['N2735']['godot_owner'])
        self.assertIn('/root/C08SaveIOWriteOptionsProof', ledger['N2735']['runtime_proof'])
        for name in ['test_c08_save_io_write_options_registration', 'test_all_c08_save_io_write_options_input_evidence_is_exact', 'test_save_io_write_options_state', 'test_reference_graph_and_actual_c08_save_io_write_options']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2735']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_write_options_state'))
        self.assertTrue(ledger['N2735']['deferred_exprs'])

    def test_all_c08_save_io_write_options_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_write_options_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2735']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_write_options_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save_io_backup_file_for_state('), state_text.index('static func source_save_io_write_options_state('))
        self.assertLess(state_text.index('static func source_save_io_write_options_state('), state_text.index('static func source_save_io_write_state('))
        self.assertIn('static func source_save_io_write_options_state(file_path: String, options: Dictionary, write_throws: bool, write_error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_write_options(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOWriteOptionsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_WRITE_OPTIONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
