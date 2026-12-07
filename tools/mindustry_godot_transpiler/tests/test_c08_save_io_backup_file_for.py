import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
BACKUP_FILE_FOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOBackupFileForProof.gd'

PROOF_KEYS = [
    'backup_file_for_appends_backup_suffix',
    'backup_file_for_keeps_parent_path',
    'backup_file_for_result_is_string',
    'backup_file_for_is_string_not_int',
    'backup_file_for_returns_one_key_envelope',
    'backup_file_for_result_has_backup_file_key',
    'backup_file_for_deterministic',
    'backup_file_for_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static Fi backupFileFor(Fi file){',
    '        return file.sibling(file.name() + "-backup." + file.extension());',
    'public class SaveIO{',
]


class C08SaveIOBackupFileForTests(unittest.TestCase):
    def test_c08_save_io_backup_file_for_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveIO.backupFileFor(Fi) (SaveIO.java:
        # 114-116) is the fourth of the five bundled
        # methods of N2606 (C8-26 SLOT-A1, the
        # SaveIO family):
        #     public static Fi backupFileFor(Fi file){
        #         return file.sibling(file.name() + "-backup." + file.extension());
        #     }
        # Fi.sibling stays in the same parent
        # directory; the frame carries the parent
        # path, the file name and the extension
        # precomputed.
        self.assertIn(
            'SaveIO.backupFileFor(Fi)',
            ledger['N2606']['java_method'],
        )
        self.assertIn(
            'source_save_io_backup_file_for_state_result.backup_file',
            ledger['N2606']['source_symbols'],
        )
        self.assertIn(
            'SourceSaveIOState.source_save_io_backup_file_for_state',
            ledger['N2606']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveIOBackupFileForProof',
            ledger['N2606']['runtime_proof'],
        )
        for name in [
            'test_c08_save_io_backup_file_for_registration',
            'test_all_c08_save_io_backup_file_for_input_evidence_is_exact',
            'test_save_io_backup_file_for_state',
            'test_reference_graph_and_actual_c08_save_io_backup_file_for',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2606']['tests'])
        for symbol_name in [
            'source_save_io_backup_file_for_state_result.backup_file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_backup_file_for_state'))
        self.assertTrue(ledger['N2606']['deferred_exprs'])

    def test_all_c08_save_io_backup_file_for_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_save_io_backup_file_for_state_input.parent_path',
            'source_save_io_backup_file_for_state_input.file_name',
            'source_save_io_backup_file_for_state_input.extension',
            'source_save_io_backup_file_for_state_result.backup_file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_backup_file_for_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2606']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_backup_file_for_state(self):
        save_io_state = SAVE_IO_STATE.read_text(encoding='utf-8')
        # SaveIO.backupFileFor(Fi) (SaveIO.java:
        # 114-116) returns file.sibling(file.name()
        # + "-backup." + file.extension()) --
        # Fi.sibling stays in the same parent
        # directory -- so the GD function joins the
        # precomputed parent path, the file name
        # plus the "-backup." suffix and the
        # extension.
        self.assertIn('static func source_save_io_backup_file_for_state(parent_path: String, file_name: String, extension: String) -> Dictionary:', save_io_state)
        self.assertIn('return {"backup_file": parent_path + "/" + file_name + "-backup." + extension}', save_io_state)
        # Placement: Java order getSaveWriter() (31)
        # -> getSaveWriter(int) (35) -> fileFor (110)
        # -> backupFileFor (114) -> getVersion (182).
        self.assertLess(
            save_io_state.index('static func source_save_io_file_for_state('),
            save_io_state.index('static func source_save_io_backup_file_for_state('),
        )
        self.assertLess(
            save_io_state.index('static func source_save_io_backup_file_for_state('),
            save_io_state.index('static func source_save_io_get_version_state('),
        )
        # The proof drives the pure function with
        # ("saves", "campaign1", "msav"): the value
        # is "saves/campaign1-backup.msav", a real
        # string, in a one-key envelope,
        # deterministic across calls.
        proof = BACKUP_FILE_FOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_backup_file_for(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOBackupFileForProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_BACKUP_FILE_FOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
