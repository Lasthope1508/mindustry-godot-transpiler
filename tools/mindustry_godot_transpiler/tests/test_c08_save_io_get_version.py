import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
GET_VERSION_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOGetVersionProof.gd'

PROOF_KEYS = [
    'version_returns_version',
    'version_result_is_int',
    'version_is_int_not_bool',
    'version_returns_one_key_envelope',
    'version_result_has_version_key',
    'version_deterministic',
    'version_stateless_across_calls',
    'version_not_null',
]

EXPECTED_EXPRS = [
    '    public static SaveVersion getVersion(){',
    '        return versionArray.peek();',
    'public class SaveIO{',
]


class C08SaveIOGetVersionTests(unittest.TestCase):
    def test_c08_save_io_get_version_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveIO.getVersion() (SaveIO.java:182-184)
        # is the last of the five bundled methods of
        # N2606 (C8-26 SLOT-A1, the SaveIO family):
        #     public static SaveVersion getVersion(){
        #         return versionArray.peek();
        #     }
        # It shares its body with getSaveWriter()
        # (A1.1 of the same bundle) but is a
        # DIFFERENT method -- the C8-26 draft
        # finding (3): NOT a twin of getSaveWriter,
        # registered separately, and the two
        # exact_exprs differ in the decl line. The
        # frame carries the peeked version as its
        # version number (SaveVersion.version,
        # SaveVersion.java:31).
        self.assertIn(
            'SaveIO.getVersion()',
            ledger['N2606']['java_method'],
        )
        self.assertIn(
            'source_save_io_get_version_state_result.version',
            ledger['N2606']['source_symbols'],
        )
        self.assertIn(
            'SourceSaveIOState.source_save_io_get_version_state',
            ledger['N2606']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveIOGetVersionProof',
            ledger['N2606']['runtime_proof'],
        )
        for name in [
            'test_c08_save_io_get_version_registration',
            'test_all_c08_save_io_get_version_input_evidence_is_exact',
            'test_save_io_get_version_state',
            'test_reference_graph_and_actual_c08_save_io_get_version',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2606']['tests'])
        for symbol_name in [
            'source_save_io_get_version_state_result.version',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_version_state'))
        self.assertTrue(ledger['N2606']['deferred_exprs'])

    def test_all_c08_save_io_get_version_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_save_io_get_version_state_input.save_version',
            'source_save_io_get_version_state_result.version',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_version_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2606']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_get_version_state(self):
        save_io_state = SAVE_IO_STATE.read_text(encoding='utf-8')
        # SaveIO.getVersion() (SaveIO.java:182-184)
        # returns versionArray.peek() -- the latest
        # save version -- so the GD function takes
        # the peeked version number as a precomputed
        # int frame input and returns it in a
        # one-key envelope. The GD function is
        # distinct from getSaveWriter even though
        # the Java bodies are identical.
        self.assertIn('static func source_save_io_get_version_state(save_version: int) -> Dictionary:', save_io_state)
        self.assertIn('return {"version": save_version}', save_io_state)
        # Placement: Java order getSaveWriter() (31)
        # -> getSaveWriter(int) (35) -> fileFor (110)
        # -> backupFileFor (114) -> getVersion (182),
        # so getVersion comes LAST in the file.
        self.assertLess(
            save_io_state.index('static func source_save_io_backup_file_for_state('),
            save_io_state.index('static func source_save_io_get_version_state('),
        )
        self.assertLess(
            save_io_state.index('static func source_save_io_get_save_writer_state('),
            save_io_state.index('static func source_save_io_get_version_state('),
        )
        # The proof drives the pure function with the
        # latest version number (13 -- Save13 is the
        # last entry of versionArray, SaveIO.java:23).
        proof = GET_VERSION_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_get_version(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOGetVersionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_GET_VERSION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
