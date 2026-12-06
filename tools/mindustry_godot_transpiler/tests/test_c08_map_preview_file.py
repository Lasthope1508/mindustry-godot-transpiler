import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PREVIEW_FILE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPreviewFileProof.gd'

PROOF_KEYS = [
    'preview_file_workshop_uses_parent_name',
    'preview_file_non_workshop_uses_name_without_extension',
    'preview_file_returns_one_key_envelope',
    'preview_file_returns_string',
    'preview_file_ends_with_v2_png',
    'preview_file_deterministic',
    'preview_file_stateless_across_calls',
    'preview_file_result_has_preview_file_key',
]

EXPECTED_EXPRS = [
    '    public Fi previewFile(){',
    '        return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapPreviewFileTests(unittest.TestCase):
    def test_c08_map_preview_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.previewFile() (Map.java:74-76) is the
        # first of the three bundled methods of
        # N2595 (C8-23 BACKUP-E, the Map path trio):
        #     public Fi previewFile(){
        #         return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");
        #     }
        # Vars.mapPreviewDirectory is a precomputed
        # global directory (Vars.java:232, assigned
        # at Vars.java:339 from
        # dataDirectory.child("previews/")) -- the
        # frame carries its path String, never the
        # live Vars. Fi.child() joins with the
        # platform separator (arc Fi.java:732,
        # new File(file, name)); on Linux that is
        # "/". The ternary picks file.parent().name()
        # for workshop maps and
        # file.nameWithoutExtension() otherwise --
        # both are precomputed String inputs. The
        # N2595 ledger entry is shared by all three
        # bundled methods, so this test asserts its
        # own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the ";
        # " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590).
        self.assertIn(
            'Map.previewFile()',
            ledger['N2595']['java_method'],
        )
        self.assertIn(
            'source_map_preview_file_state_result.preview_file',
            ledger['N2595']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_preview_file_state',
            ledger['N2595']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapPreviewFileProof',
            ledger['N2595']['runtime_proof'],
        )
        for name in [
            'test_c08_map_preview_file_registration',
            'test_all_c08_map_preview_file_input_evidence_is_exact',
            'test_map_preview_file_state',
            'test_reference_graph_and_actual_c08_map_preview_file',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2595']['tests'])
        for symbol_name in [
            'source_map_preview_file_state_input.map_preview_directory',
            'source_map_preview_file_state_input.workshop',
            'source_map_preview_file_state_input.file_parent_name',
            'source_map_preview_file_state_input.file_name_without_extension',
            'source_map_preview_file_state_result.preview_file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_preview_file_state'))
        self.assertTrue(ledger['N2595']['deferred_exprs'])

    def test_all_c08_map_preview_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_preview_file_state_input.map_preview_directory',
            'source_map_preview_file_state_input.workshop',
            'source_map_preview_file_state_input.file_parent_name',
            'source_map_preview_file_state_input.file_name_without_extension',
            'source_map_preview_file_state_result.preview_file',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_preview_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2595']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_preview_file_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.previewFile() (Map.java:74-76) returns
        # Vars.mapPreviewDirectory.child(... +
        # "_v2.png") -- the preview PNG path under
        # the precomputed preview directory. The
        # workshop branch uses file.parent().name(),
        # the non-workshop branch uses
        # file.nameWithoutExtension() -- two branches
        # of the same workshop ternary, pinned
        # separately, never merged into one input.
        # This slice ports ONLY previewFile(): it
        # does NOT touch cacheFile() / toString()
        # (Map.java:78-80, 247-253, the other two
        # N2595 methods) and does NOT touch
        # createSteamPreview() (Map.java:214-217, a
        # different live Steam method with an
        # exists()/extEquals guard).
        self.assertIn('static func source_map_preview_file_state(map_preview_directory: String, workshop: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:', map_state)
        self.assertIn('return {"preview_file": map_preview_directory + "/" + (file_parent_name if workshop else file_name_without_extension) + "_v2.png"}', map_state)
        # Placement: previewFile() is the FIRST of
        # the three path-trio functions in
        # SourceMapState.gd, AFTER the N2590 steam
        # family, in Java order previewFile ->
        # cacheFile -> toString (74 < 78 < 247).
        self.assertLess(
            map_state.index('static func source_map_steam_tag_state('),
            map_state.index('static func source_map_preview_file_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_preview_file_state('),
            map_state.index('static func source_map_cache_file_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_preview_file_state('),
            map_state.index('static func source_map_to_string_state('),
        )
        # The proof calls the pure function with
        # precomputed frame inputs (no live tick, no
        # game state) and pins the joined path for
        # BOTH workshop branches.
        proof = PREVIEW_FILE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_preview_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPreviewFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PREVIEW_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
