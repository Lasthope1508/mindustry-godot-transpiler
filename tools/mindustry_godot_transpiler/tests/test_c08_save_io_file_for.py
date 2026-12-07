import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
FILE_FOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOFileForProof.gd'

PROOF_KEYS = [
    'file_for_joins_directory_slot_extension',
    'file_for_result_is_string',
    'file_for_is_string_not_int',
    'file_for_returns_one_key_envelope',
    'file_for_result_has_file_key',
    'file_for_deterministic',
    'file_for_stateless_across_calls',
    'file_for_not_null',
]

EXPECTED_EXPRS = [
    '    public static Fi fileFor(int slot){',
    '        return saveDirectory.child(slot + "." + Vars.saveExtension);',
    'public class SaveIO{',
]


class C08SaveIOFileForTests(unittest.TestCase):
    def test_c08_save_io_file_for_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveIO.fileFor(int) (SaveIO.java:110-112)
        # is the third of the five bundled methods
        # of N2606 (C8-26 SLOT-A1, the SaveIO
        # family):
        #     public static Fi fileFor(int slot){
        #         return saveDirectory.child(slot + "." + Vars.saveExtension);
        #     }
        # Fi.child joins with "/" (the Map path trio
        # N2595 precedent) and Vars.saveExtension is
        # "msav" (Vars.java:256); the frame carries
        # the save directory path, the slot and the
        # extension precomputed.
        self.assertIn(
            'SaveIO.fileFor(int)',
            ledger['N2606']['java_method'],
        )
        self.assertIn(
            'source_save_io_file_for_state_result.file',
            ledger['N2606']['source_symbols'],
        )
        self.assertIn(
            'SourceSaveIOState.source_save_io_file_for_state',
            ledger['N2606']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveIOFileForProof',
            ledger['N2606']['runtime_proof'],
        )
        for name in [
            'test_c08_save_io_file_for_registration',
            'test_all_c08_save_io_file_for_input_evidence_is_exact',
            'test_save_io_file_for_state',
            'test_reference_graph_and_actual_c08_save_io_file_for',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2606']['tests'])
        for symbol_name in [
            'source_save_io_file_for_state_result.file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_file_for_state'))
        self.assertTrue(ledger['N2606']['deferred_exprs'])

    def test_all_c08_save_io_file_for_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_save_io_file_for_state_input.save_directory',
            'source_save_io_file_for_state_input.slot',
            'source_save_io_file_for_state_input.save_extension',
            'source_save_io_file_for_state_result.file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_file_for_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2606']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_file_for_state(self):
        save_io_state = SAVE_IO_STATE.read_text(encoding='utf-8')
        # SaveIO.fileFor(int) (SaveIO.java:110-112)
        # returns saveDirectory.child(slot + "." +
        # Vars.saveExtension) -- Fi.child joins with
        # "/" -- so the GD function concatenates the
        # precomputed directory, the slot as a
        # decimal string and the extension with "/"
        # and "." separators.
        self.assertIn('static func source_save_io_file_for_state(save_directory: String, slot: int, save_extension: String) -> Dictionary:', save_io_state)
        self.assertIn('return {"file": save_directory + "/" + str(slot) + "." + save_extension}', save_io_state)
        # Placement: Java order getSaveWriter() (31)
        # -> getSaveWriter(int) (35) -> fileFor (110)
        # -> backupFileFor (114) -> getVersion (182).
        self.assertLess(
            save_io_state.index('static func source_save_io_get_save_writer_int_state('),
            save_io_state.index('static func source_save_io_file_for_state('),
        )
        self.assertLess(
            save_io_state.index('static func source_save_io_file_for_state('),
            save_io_state.index('static func source_save_io_backup_file_for_state('),
        )
        # The proof drives the pure function with
        # ("saves", 3, "msav"): the value is the
        # joined path "saves/3.msav", a real string,
        # in a one-key envelope, deterministic
        # across calls, never null.
        proof = FILE_FOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_file_for(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOFileForProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_FILE_FOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
