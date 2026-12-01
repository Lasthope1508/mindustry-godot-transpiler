import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVE_FILE_READER_STATE = ROOT / 'godot-mindustry/src/game/SourceSaveFileReaderState.gd'
MAP_FALLBACK_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveFileReaderMapFallbackProof.gd'

PROOF_KEYS = [
    'map_fallback_returns_legacy_mech_pad',
    'map_fallback_returns_legacy_unit_factory',
    'map_fallback_returns_legacy_unit_factory_air',
    'map_fallback_returns_legacy_block_rename',
    'map_fallback_returns_payload_conveyor',
    'map_fallback_keeps_unknown_name',
    'map_fallback_keeps_empty_name',
    'map_fallback_returns_one_key_envelope',
]


class C08SaveFileReaderMapFallbackTests(unittest.TestCase):
    def test_c08_save_file_reader_map_fallback_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2561']['godot_owner'], 'SourceSaveFileReaderState.source_save_file_reader_map_fallback_state')
        # SaveFileReader.mapFallback(String)
        # (SaveFileReader.java:83-85) is a pure
        # static lookup on the frame: `return
        # fallback.get(name, name);` -- a name
        # absent from the table keeps its own name
        # (the default is the name itself), never
        # null, and there is no second fallback.
        # The table is the legacy unit-factory /
        # mech-pad table (SaveFileReader.java:11),
        # NOT SaveVersion.modContentNameMap (the
        # block renames getByName uses in N2554).
        # No SaveFileReader method was ported
        # before this slice. This slice is CLEAN --
        # its body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        self.assertEqual(
            ledger['N2561']['java_method'],
            'SaveFileReader.mapFallback(String)',
        )
        self.assertEqual(
            ledger['N2561']['source_symbols'],
            [
                'source_save_file_reader_map_fallback_state_input.name',
                'source_save_file_reader_map_fallback_state_input.fallback',
                'source_save_file_reader_map_fallback_state_result.name',
            ],
        )
        for name in ledger['N2561']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/io/SaveFileReader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveFileReaderState.source_save_file_reader_map_fallback_state'))
        self.assertEqual(ledger['N2561']['runtime_proof'], '/root/C08SaveFileReaderMapFallbackProof')
        self.assertEqual(
            ledger['N2561']['tests'],
            [
                'test_c08_save_file_reader_map_fallback_registration',
                'test_all_c08_save_file_reader_map_fallback_input_evidence_is_exact',
                'test_save_file_reader_map_fallback_state',
                'test_reference_graph_and_actual_c08_save_file_reader_map_fallback',
            ],
        )
        self.assertTrue(ledger['N2561']['deferred_exprs'])

    def test_all_c08_save_file_reader_map_fallback_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2561']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveFileReaderState.source_save_file_reader_map_fallback_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveFileReader.java').read_text(encoding='utf-8')
        for expr in ledger['N2561']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_save_file_reader_map_fallback_state(self):
        save_file_reader_state = SAVE_FILE_READER_STATE.read_text(encoding='utf-8')
        # SaveFileReader.mapFallback(String)
        # (SaveFileReader.java:83-85): a single
        # static lookup -- `return
        # fallback.get(name, name);` -- the frame
        # takes the fallback table as a precomputed
        # Dictionary input and returns the mapped
        # name, or the name itself when absent.
        self.assertIn('static func source_save_file_reader_map_fallback_state(name: String, fallback: Dictionary) -> Dictionary:', save_file_reader_state)
        self.assertIn('return {"name": fallback.get(name, name)}', save_file_reader_state)
        proof = MAP_FALLBACK_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_file_reader_map_fallback(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveFileReaderMapFallbackProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_FILE_READER_MAP_FALLBACK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
