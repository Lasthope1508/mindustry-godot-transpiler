import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOGetMetaProof.gd'

PROOF_KEYS = ['file_meta_returned', 'file_source', 'no_log_on_success', 'backup_fallback', 'logged_file_error', 'backup_throw_propagates', 'meta_identity', 'paths_echoed']

EXPECTED_EXPRS = ['    public static SaveMeta getMeta(Fi file){', '            return getMeta(getStream(file));', '        }catch(Throwable e){', '            Log.err(e);', '            return getMeta(getBackupStream(file));']

INPUT_SYMBOLS = ['source_save_io_get_meta_state_input.file_path', 'source_save_io_get_meta_state_input.backup_path', 'source_save_io_get_meta_state_input.file_meta', 'source_save_io_get_meta_state_input.file_throws', 'source_save_io_get_meta_state_input.file_error', 'source_save_io_get_meta_state_input.backup_meta', 'source_save_io_get_meta_state_input.backup_throws', 'source_save_io_get_meta_state_input.backup_error', 'source_save_io_get_meta_state_result.file', 'source_save_io_get_meta_state_result.backup_file', 'source_save_io_get_meta_state_result.meta', 'source_save_io_get_meta_state_result.source', 'source_save_io_get_meta_state_result.logged_error', 'source_save_io_get_meta_state_result.throws', 'source_save_io_get_meta_state_result.error']


class C08SaveIoGetMetaTests(unittest.TestCase):
    def test_c08_save_io_get_meta_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.getMeta(Fi)', ledger['N2735']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2735']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_get_meta_state', ledger['N2735']['godot_owner'])
        self.assertIn('/root/C08SaveIOGetMetaProof', ledger['N2735']['runtime_proof'])
        for name in ['test_c08_save_io_get_meta_registration', 'test_all_c08_save_io_get_meta_input_evidence_is_exact', 'test_save_io_get_meta_state', 'test_reference_graph_and_actual_c08_save_io_get_meta']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2735']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_meta_state'))
        self.assertTrue(ledger['N2735']['deferred_exprs'])

    def test_all_c08_save_io_get_meta_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_meta_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2735']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_get_meta_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save_io_is_save_valid_stream_state('), state_text.index('static func source_save_io_get_meta_state('))
        self.assertLess(state_text.index('static func source_save_io_get_meta_state('), state_text.index('static func source_save_io_get_meta_stream_state('))
        self.assertIn('static func source_save_io_get_meta_state(file_path: String, backup_path: String, file_meta: Variant, file_throws: bool, file_error: String, backup_meta: Variant, backup_throws: bool, backup_error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_get_meta(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOGetMetaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_GET_META_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
