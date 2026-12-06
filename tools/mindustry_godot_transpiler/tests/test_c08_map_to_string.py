import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
TO_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapToStringProof.gd'

PROOF_KEYS = [
    'to_string_includes_file_path',
    'to_string_custom_true_lowercase',
    'to_string_custom_false_lowercase',
    'to_string_includes_tags_string',
    'to_string_returns_one_key_envelope',
    'to_string_returns_string',
    'to_string_deterministic',
    'to_string_result_has_to_string_key',
]

EXPECTED_EXPRS = [
    '    public String toString(){',
    '        return "Map{" +',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapToStringTests(unittest.TestCase):
    def test_c08_map_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.toString() (Map.java:247-253) is the
        # third of the three bundled methods of
        # N2595 (C8-23 BACKUP-E, the Map path trio):
        #     public String toString(){
        #         return "Map{" +
        #         "file='" + file + '\'' +
        #         ", custom=" + custom +
        #         ", tags=" + tags +
        #         '}';
        #     }
        # `file` is a Fi -- the frame carries its
        # path String. `custom` is a bool, rendered
        # "true"/"false" lowercase by Java
        # String.valueOf(boolean). `tags` is a
        # StringMap -- the frame carries the
        # PRECOMPUTED tags_string in arc
        # ObjectMap.toString() format ({k=v, k=v},
        # hash-table internal order, verified at
        # arc-core ObjectMap.java:638-640); GD does
        # NOT reproduce hash order, so the tags are
        # never joined from a Dictionary here. This
        # is NOT MappableContent.toString() (ctype,
        # `return name;` -- N1784): a different
        # class, a different return; the decl
        # `public String toString(){` is shared
        # (decl-share, precedent N2493/N2583/N2584)
        # but the decl+return pair is empty. The
        # N2595 ledger entry is shared by all three
        # bundled methods, so this test asserts its
        # own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the ";
        # " separator precedent of N1800/N1803/
        # N1807/N2581/N2582/N2583/N2584/N2585/N2586/
        # N2587/N2589/N2590).
        self.assertIn(
            'Map.toString()',
            ledger['N2595']['java_method'],
        )
        self.assertIn(
            'source_map_to_string_state_result.to_string',
            ledger['N2595']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_to_string_state',
            ledger['N2595']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapToStringProof',
            ledger['N2595']['runtime_proof'],
        )
        for name in [
            'test_c08_map_to_string_registration',
            'test_all_c08_map_to_string_input_evidence_is_exact',
            'test_map_to_string_state',
            'test_reference_graph_and_actual_c08_map_to_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2595']['tests'])
        for symbol_name in [
            'source_map_to_string_state_input.file_path',
            'source_map_to_string_state_input.custom',
            'source_map_to_string_state_input.tags_string',
            'source_map_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_to_string_state'))
        self.assertTrue(ledger['N2595']['deferred_exprs'])

    def test_all_c08_map_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_to_string_state_input.file_path',
            'source_map_to_string_state_input.custom',
            'source_map_to_string_state_input.tags_string',
            'source_map_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2595']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_to_string_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.toString() (Map.java:247-253) renders
        # "Map{file='<path>', custom=<true|false>,
        # tags=<tags_string>}" -- file_path is the
        # precomputed Fi path, custom renders
        # lowercase, tags_string is precomputed in
        # arc ObjectMap.toString() format. This
        # slice ports ONLY toString(): it does NOT
        # touch previewFile() / cacheFile()
        # (Map.java:74-76, 78-80, the other two
        # N2595 methods) and does NOT touch
        # MappableContent.toString() (ctype,
        # `return name;` -- N1784).
        self.assertIn('static func source_map_to_string_state(file_path: String, custom: bool, tags_string: String) -> Dictionary:', map_state)
        self.assertIn('return {"to_string": "Map{file=\'" + file_path + "\', custom=" + str(custom).to_lower() + ", tags=" + tags_string + "}"}', map_state)
        # Placement: toString() is the THIRD (last)
        # of the three path-trio functions in
        # SourceMapState.gd, AFTER cacheFile(), in
        # Java order previewFile -> cacheFile ->
        # toString (74 < 78 < 247).
        self.assertLess(
            map_state.index('static func source_map_cache_file_state('),
            map_state.index('static func source_map_to_string_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_preview_file_state('),
            map_state.index('static func source_map_to_string_state('),
        )
        # The proof calls the pure function with
        # precomputed frame inputs (no live tick, no
        # game state) and pins the rendered string,
        # including both lowercase bool spellings.
        proof = TO_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
