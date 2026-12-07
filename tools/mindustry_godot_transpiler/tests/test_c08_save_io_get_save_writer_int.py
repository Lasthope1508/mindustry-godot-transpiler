import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
GET_SAVE_WRITER_INT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveIOGetSaveWriterIntProof.gd'

PROOF_KEYS = [
    'save_writer_int_present_returns_version',
    'save_writer_int_absent_returns_null',
    'save_writer_int_present_is_int',
    'save_writer_int_absent_is_null_not_zero',
    'save_writer_int_returns_one_key_envelope',
    'save_writer_int_result_has_save_writer_key',
    'save_writer_int_deterministic',
    'save_writer_int_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static @Nullable SaveVersion getSaveWriter(int version){',
    '        return versions.get(version);',
    'public class SaveIO{',
]


class C08SaveIOGetSaveWriterIntTests(unittest.TestCase):
    def test_c08_save_io_get_save_writer_int_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SaveIO.getSaveWriter(int) (SaveIO.java:
        # 35-37) is the second of the five bundled
        # methods of N2606 (C8-26 SLOT-A1, the
        # SaveIO family):
        #     public static @Nullable SaveVersion getSaveWriter(int version){
        #         return versions.get(version);
        #     }
        # versions (SaveIO.java:22) is a static
        # IntMap<SaveVersion>; ObjectMap.get returns
        # null for an absent key, so the frame
        # carries a precomputed presence bool and
        # the version number, and the GD function
        # returns the version when present, null
        # when absent (never 0).
        self.assertIn(
            'SaveIO.getSaveWriter(int)',
            ledger['N2606']['java_method'],
        )
        self.assertIn(
            'source_save_io_get_save_writer_int_state_result.save_writer',
            ledger['N2606']['source_symbols'],
        )
        self.assertIn(
            'SourceSaveIOState.source_save_io_get_save_writer_int_state',
            ledger['N2606']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SaveIOGetSaveWriterIntProof',
            ledger['N2606']['runtime_proof'],
        )
        for name in [
            'test_c08_save_io_get_save_writer_int_registration',
            'test_all_c08_save_io_get_save_writer_int_input_evidence_is_exact',
            'test_save_io_get_save_writer_int_state',
            'test_reference_graph_and_actual_c08_save_io_get_save_writer_int',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2606']['tests'])
        for symbol_name in [
            'source_save_io_get_save_writer_int_state_result.save_writer',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_save_writer_int_state'))
        self.assertTrue(ledger['N2606']['deferred_exprs'])

    def test_all_c08_save_io_get_save_writer_int_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_save_io_get_save_writer_int_state_input.version_present',
            'source_save_io_get_save_writer_int_state_input.save_version',
            'source_save_io_get_save_writer_int_state_result.save_writer',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_io_get_save_writer_int_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2606']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_io_get_save_writer_int_state(self):
        save_io_state = SAVE_IO_STATE.read_text(encoding='utf-8')
        # SaveIO.getSaveWriter(int) (SaveIO.java:
        # 35-37) returns versions.get(version) --
        # the SaveVersion for the requested version
        # number, or null when the map has no such
        # key -- so the GD function takes a
        # precomputed presence bool plus the version
        # number and returns the version when
        # present, null when absent.
        self.assertIn('static func source_save_io_get_save_writer_int_state(version_present: bool, save_version: int) -> Dictionary:', save_io_state)
        self.assertIn('return {"save_writer": save_version if version_present else null}', save_io_state)
        # Placement: Java order getSaveWriter() (31)
        # -> getSaveWriter(int) (35) -> fileFor (110)
        # -> backupFileFor (114) -> getVersion (182).
        self.assertLess(
            save_io_state.index('static func source_save_io_get_save_writer_state('),
            save_io_state.index('static func source_save_io_get_save_writer_int_state('),
        )
        self.assertLess(
            save_io_state.index('static func source_save_io_get_save_writer_int_state('),
            save_io_state.index('static func source_save_io_file_for_state('),
        )
        # The proof drives the pure function with a
        # present version (7) and an absent one
        # (false): present returns the version int,
        # absent returns null -- never 0.
        proof = GET_SAVE_WRITER_INT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_io_get_save_writer_int(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveIOGetSaveWriterIntProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_IO_GET_SAVE_WRITER_INT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
