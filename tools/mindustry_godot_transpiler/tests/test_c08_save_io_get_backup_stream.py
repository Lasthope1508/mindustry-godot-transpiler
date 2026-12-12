import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOGetBackupStreamProof.gd'

PROOF_KEYS = ['backup_read', 'file_echoed', 'stream_kind', 'inflater_wrapped', 'buffer_size_8192', 'empty_paths', 'distinct_from_file', 'descriptor_stable']

EXPECTED_EXPRS = ['    public static DataInputStream getBackupStream(Fi file){', '        return new DataInputStream(new InflaterInputStream(backupFileFor(file).read(bufferSize)));']

INPUT_SYMBOLS = ['source_save_io_get_backup_stream_state_input.file_path', 'source_save_io_get_backup_stream_state_input.backup_path', 'source_save_io_get_backup_stream_state_result.file', 'source_save_io_get_backup_stream_state_result.backup_file', 'source_save_io_get_backup_stream_state_result.stream_kind', 'source_save_io_get_backup_stream_state_result.inflater', 'source_save_io_get_backup_stream_state_result.buffer_size']


class C08SaveIoGetBackupStreamTests(unittest.TestCase):
    def test_c08_save_io_get_backup_stream_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.getBackupStream(Fi)', ledger['N2734']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2734']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_get_backup_stream_state', ledger['N2734']['godot_owner'])
        self.assertIn('/root/C08SaveIOGetBackupStreamProof', ledger['N2734']['runtime_proof'])
        for name in ['test_c08_save_io_get_backup_stream_registration', 'test_all_c08_save_io_get_backup_stream_input_evidence_is_exact', 'test_save_io_get_backup_stream_state', 'test_reference_graph_and_actual_c08_save_io_get_backup_stream']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2734']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_backup_stream_state'))
        self.assertTrue(ledger['N2734']['deferred_exprs'])

    def test_all_c08_save_io_get_backup_stream_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_backup_stream_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2734']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_get_backup_stream_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save_io_get_stream_state('), state_text.index('static func source_save_io_get_backup_stream_state('))
        self.assertLess(state_text.index('static func source_save_io_get_backup_stream_state('), state_text.index('static func source_save_io_is_save_valid_state('))
        self.assertIn('static func source_save_io_get_backup_stream_state(file_path: String, backup_path: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_get_backup_stream(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOGetBackupStreamProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_GET_BACKUP_STREAM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
