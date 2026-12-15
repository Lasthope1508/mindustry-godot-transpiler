import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIoLoadFileContextProof.gd'

PROOF_KEYS = ['ok_primary_load', 'backup_path_built', 'throw_logs_then_backup', 'backup_success_completes', 'backup_throw_unwrapped', 'no_backup_rethrows_cause', 'buffer_size_8192', 'independent_calls']

EXPECTED_EXPRS = ['    public static void load(Fi file, WorldContext context) throws SaveException{', '            load(new InflaterInputStream(file.read(bufferSize)), context);', '        }catch(SaveException e){', '            Fi backup = file.sibling(file.name() + "-backup." + file.extension());', '            if(backup.exists()){', '                load(new InflaterInputStream(backup.read(bufferSize)), context);', '                throw new SaveException(e.getCause());']

INPUT_SYMBOLS = ['source_save_io_load_file_context_state_input.parent_path', 'source_save_io_load_file_context_state_input.file_name', 'source_save_io_load_file_context_state_input.extension', 'source_save_io_load_file_context_state_input.context', 'source_save_io_load_file_context_state_input.load_throws', 'source_save_io_load_file_context_state_input.error', 'source_save_io_load_file_context_state_input.cause', 'source_save_io_load_file_context_state_input.backup_exists', 'source_save_io_load_file_context_state_input.backup_load_throws', 'source_save_io_load_file_context_state_input.backup_error', 'source_save_io_load_file_context_state_result.ops', 'source_save_io_load_file_context_state_result.file', 'source_save_io_load_file_context_state_result.backup_file', 'source_save_io_load_file_context_state_result.used_backup', 'source_save_io_load_file_context_state_result.error', 'source_save_io_load_file_context_state_result.cause', 'source_save_io_load_file_context_state_result.thrown', 'source_save_io_load_file_context_state_result.completed']


class C08SaveIoLoadFileContextTests(unittest.TestCase):
    def test_c08_save_io_load_file_context_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.load(Fi, WorldContext)', ledger['N2781']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2781']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_load_file_context_state', ledger['N2781']['godot_owner'])
        self.assertIn('/root/C08SaveIoLoadFileContextProof', ledger['N2781']['runtime_proof'])
        for name in ['test_c08_save_io_load_file_context_registration', 'test_all_c08_save_io_load_file_context_input_evidence_is_exact', 'test_save_io_load_file_context_state', 'test_reference_graph_and_actual_c08_save_io_load_file_context']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2781']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_io_load_file_context_state'))
        self.assertTrue(ledger['N2781']['deferred_exprs'])

    def test_all_c08_save_io_load_file_context_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_load_file_context_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2781']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_load_file_context_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_io_load_file_context_state(', state)
        self.assertLess(state.index('static func source_save_io_load_file_state('), state.index('static func source_save_io_load_file_context_state('))
        self.assertLess(state.index('static func source_save_io_load_file_context_state('), state.index('static func source_save_io_load_stream_context_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_load_file_context(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIoLoadFileContextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_LOAD_FILE_CONTEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
