import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
GET_SAVE_WRITER_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOGetSaveWriterProof.gd'

PROOF_KEYS = [
    'save_writer_returns_version',
    'save_writer_result_is_int',
    'save_writer_is_int_not_bool',
    'save_writer_returns_one_key_envelope',
    'save_writer_result_has_save_writer_key',
    'save_writer_deterministic',
    'save_writer_stateless_across_calls',
    'save_writer_not_null',
]

EXPECTED_EXPRS = [
    '    public static SaveVersion getSaveWriter(){',
    '        return versionArray.peek();',
    'public class SaveIO{',
]


class C08SaveIOGetSaveWriterTests(unittest.TestCase):
    def test_c08_save_io_get_save_writer_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveIO.getSaveWriter() (SaveIO.java:31-33) is
        # the first of the five bundled methods of
        # N2606 (C8-26 SLOT-A1, the SaveIO family --
        # the first slice of the io cluster):
        #     public static SaveVersion getSaveWriter(){
        #         return versionArray.peek();
        #     }
        # versionArray (SaveIO.java:23) is a static
        # Seq<SaveVersion>; the frame carries the
        # peeked version as its version number
        # (SaveVersion.version, SaveVersion.java:31).
        # The N2606 ledger entry is shared by all
        # five bundled methods, so this test asserts
        # its own method/symbols/proof are present
        # in the combined entry (combined
        # java_method, godot_owner and runtime_proof
        # use the "; " separator precedent of
        # N1800/N2585/N2599).
        self.assertIn(
            'SaveIO.getSaveWriter()',
            ledger['N2606']['java_method'],
        )
        self.assertIn(
            'source_save_io_get_save_writer_state_result.save_writer',
            ledger['N2606']['source_symbols'],
        )
        self.assertIn(
            'SourceSaveIOState.source_save_io_get_save_writer_state',
            ledger['N2606']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveIOGetSaveWriterProof',
            ledger['N2606']['runtime_proof'],
        )
        for name in [
            'test_c08_save_io_get_save_writer_registration',
            'test_all_c08_save_io_get_save_writer_input_evidence_is_exact',
            'test_save_io_get_save_writer_state',
            'test_reference_graph_and_actual_c08_save_io_get_save_writer',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2606']['tests'])
        for symbol_name in [
            'source_save_io_get_save_writer_state_result.save_writer',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_save_writer_state'))
        self.assertTrue(ledger['N2606']['deferred_exprs'])

    def test_all_c08_save_io_get_save_writer_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_save_io_get_save_writer_state_input.save_version',
            'source_save_io_get_save_writer_state_result.save_writer',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_save_writer_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2606']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_get_save_writer_state(self):
        save_io_state = SAVE_IO_STATE.read_text(encoding='utf-8')
        # SaveIO.getSaveWriter() (SaveIO.java:31-33)
        # returns versionArray.peek() -- the latest
        # save version -- so the GD function takes
        # the peeked version number as a precomputed
        # int frame input and returns it in a
        # one-key envelope.
        self.assertIn('static func source_save_io_get_save_writer_state(save_version: int) -> Dictionary:', save_io_state)
        self.assertIn('return {"save_writer": save_version}', save_io_state)
        # Placement: Java order getSaveWriter() (31)
        # -> getSaveWriter(int) (35) -> fileFor (110)
        # -> backupFileFor (114) -> getVersion (182).
        self.assertLess(
            save_io_state.index('static func source_save_io_get_save_writer_state('),
            save_io_state.index('static func source_save_io_get_save_writer_int_state('),
        )
        self.assertLess(
            save_io_state.index('static func source_save_io_get_save_writer_state('),
            save_io_state.index('static func source_save_io_file_for_state('),
        )
        # The proof drives the pure function with the
        # latest version number (13 -- Save13 is the
        # last entry of versionArray, SaveIO.java:23):
        # the value is the version int, in a one-key
        # envelope, deterministic across calls, never
        # null.
        proof = GET_SAVE_WRITER_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_get_save_writer(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOGetSaveWriterProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_GET_SAVE_WRITER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
