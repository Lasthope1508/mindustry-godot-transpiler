import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
CACHE_FILE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapCacheFileProof.gd'

PROOF_KEYS = [
    'cache_file_workshop_uses_workshop_cache_dat',
    'cache_file_non_workshop_uses_cache_v2_dat',
    'cache_file_returns_one_key_envelope',
    'cache_file_returns_string',
    'cache_file_ends_with_dat',
    'cache_file_deterministic',
    'cache_file_stateless_across_calls',
    'cache_file_result_has_cache_file_key',
]

EXPECTED_EXPRS = [
    '    public Fi cacheFile(){',
    '        return Vars.mapPreviewDirectory.child(workshop ? file.parent().name() + "-workshop-cache.dat" : file.nameWithoutExtension() + "-cache_v2.dat");',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapCacheFileTests(unittest.TestCase):
    def test_c08_map_cache_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.cacheFile() (Map.java:78-80) is the
        # second of the three bundled methods of
        # N2595 (C8-23 BACKUP-E, the Map path trio):
        #     public Fi cacheFile(){
        #         return Vars.mapPreviewDirectory.child(workshop ? file.parent().name() + "-workshop-cache.dat" : file.nameWithoutExtension() + "-cache_v2.dat");
        #     }
        # Same frame as previewFile(): the
        # precomputed preview-directory path
        # (Vars.java:232), the workshop flag, and
        # the two precomputed name inputs. The
        # workshop branch appends
        # "-workshop-cache.dat" to the parent name,
        # the non-workshop branch appends
        # "-cache_v2.dat" to the name without
        # extension -- the SUFFIXES differ per
        # branch, so the proof pins both branches
        # separately. The N2595 ledger entry is
        # shared by all three bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of N1800/N1803/N1807/N2581/
        # N2582/N2583/N2584/N2585/N2586/N2587/N2589/
        # N2590).
        self.assertIn(
            'Map.cacheFile()',
            ledger['N2595']['java_method'],
        )
        self.assertIn(
            'source_map_cache_file_state_result.cache_file',
            ledger['N2595']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_cache_file_state',
            ledger['N2595']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapCacheFileProof',
            ledger['N2595']['runtime_proof'],
        )
        for name in [
            'test_c08_map_cache_file_registration',
            'test_all_c08_map_cache_file_input_evidence_is_exact',
            'test_map_cache_file_state',
            'test_reference_graph_and_actual_c08_map_cache_file',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2595']['tests'])
        for symbol_name in [
            'source_map_cache_file_state_input.map_preview_directory',
            'source_map_cache_file_state_input.workshop',
            'source_map_cache_file_state_input.file_parent_name',
            'source_map_cache_file_state_input.file_name_without_extension',
            'source_map_cache_file_state_result.cache_file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_cache_file_state'))
        self.assertTrue(ledger['N2595']['deferred_exprs'])

    def test_all_c08_map_cache_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_cache_file_state_input.map_preview_directory',
            'source_map_cache_file_state_input.workshop',
            'source_map_cache_file_state_input.file_parent_name',
            'source_map_cache_file_state_input.file_name_without_extension',
            'source_map_cache_file_state_result.cache_file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_cache_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2595']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_cache_file_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.cacheFile() (Map.java:78-80) returns
        # Vars.mapPreviewDirectory.child(...): the
        # workshop branch is parent name +
        # "-workshop-cache.dat", the non-workshop
        # branch is name without extension +
        # "-cache_v2.dat". This slice ports ONLY
        # cacheFile(): it does NOT touch
        # previewFile() / toString() (Map.java:74-76,
        # 247-253, the other two N2595 methods).
        self.assertIn('static func source_map_cache_file_state(map_preview_directory: String, workshop: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:', map_state)
        self.assertIn('return {"cache_file": map_preview_directory + "/" + (file_parent_name + "-workshop-cache.dat" if workshop else file_name_without_extension + "-cache_v2.dat")}', map_state)
        # Placement: cacheFile() is the SECOND of
        # the three path-trio functions in
        # SourceMapState.gd, AFTER previewFile() and
        # BEFORE toString(), in Java order (74 < 78
        # < 247).
        self.assertLess(
            map_state.index('static func source_map_preview_file_state('),
            map_state.index('static func source_map_cache_file_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_cache_file_state('),
            map_state.index('static func source_map_to_string_state('),
        )
        # The proof calls the pure function with
        # precomputed frame inputs (no live tick, no
        # game state) and pins the joined path for
        # BOTH workshop branches.
        proof = CACHE_FILE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_cache_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapCacheFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_CACHE_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
