import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOSaveOptionsProof.gd'

PROOF_KEYS = ['exists_success', 'exists_throw_restores', 'absent_success', 'absent_throw_no_restore', 'ops_order', 'error_wrapped', 'options_identity', 'paths_echoed']

EXPECTED_EXPRS = ['    public static void save(Fi file, SaveOptions options){', '        boolean exists = file.exists();', '        if(exists) file.moveTo(backupFileFor(file));', '        try{', '            write(file, options);', '        }catch(Throwable e){', '            if(exists) backupFileFor(file).moveTo(file);', '            throw new RuntimeException(e);']

INPUT_SYMBOLS = ['source_save_io_save_options_state_input.file_path', 'source_save_io_save_options_state_input.backup_path', 'source_save_io_save_options_state_input.exists', 'source_save_io_save_options_state_input.options', 'source_save_io_save_options_state_input.write_throws', 'source_save_io_save_options_state_input.write_error', 'source_save_io_save_options_state_result.file', 'source_save_io_save_options_state_result.backup_file', 'source_save_io_save_options_state_result.moved_to_backup', 'source_save_io_save_options_state_result.ops', 'source_save_io_save_options_state_result.restored', 'source_save_io_save_options_state_result.throws', 'source_save_io_save_options_state_result.error', 'source_save_io_save_options_state_result.options']


class C08SaveIoSaveOptionsTests(unittest.TestCase):
    def test_c08_save_io_save_options_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveIO.save(Fi, SaveOptions)', ledger['N2734']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2734']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_io_save_options_state', ledger['N2734']['godot_owner'])
        self.assertIn('/root/C08SaveIOSaveOptionsProof', ledger['N2734']['runtime_proof'])
        for name in ['test_c08_save_io_save_options_registration', 'test_all_c08_save_io_save_options_input_evidence_is_exact', 'test_save_io_save_options_state', 'test_reference_graph_and_actual_c08_save_io_save_options']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2734']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_save_options_state'))
        self.assertTrue(ledger['N2734']['deferred_exprs'])

    def test_all_c08_save_io_save_options_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_save_options_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2734']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_save_options_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save_io_save_state('), state_text.index('static func source_save_io_save_options_state('))
        self.assertLess(state_text.index('static func source_save_io_save_options_state('), state_text.index('static func source_save_io_get_stream_state('))
        self.assertIn('static func source_save_io_save_options_state(file_path: String, backup_path: String, exists: bool, options: Dictionary, write_throws: bool, write_error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_save_options(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOSaveOptionsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_SAVE_OPTIONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
