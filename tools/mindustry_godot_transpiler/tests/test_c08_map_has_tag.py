import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
HAS_TAG_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapHasTagProof.gd'

PROOF_KEYS = [
    'has_tag_present_value_true',
    'has_tag_missing_false',
    'has_tag_empty_false',
    'has_tag_whitespace_false',
    'has_tag_other_key_false',
    'has_tag_returns_one_key_envelope',
    'has_tag_returns_bool',
    'has_tag_deterministic',
]

EXPECTED_EXPRS = [
    '    public boolean hasTag(String name){',
    '        return tags.containsKey(name) && !tags.get(name).trim().isEmpty();',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapHasTagTests(unittest.TestCase):
    def test_c08_map_has_tag_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.hasTag(String) (Map.java:156-158) is the
        # fifth of the five bundled methods of N2589
        # (C8-22 BACKUP-D, the Map tag-chain: name/
        # author/description delegate into tag(String),
        # tag delegates into hasTag(String)):
        #     public boolean hasTag(String name){
        #         return tags.containsKey(name) && !tags.get(name).trim().isEmpty();
        #     }
        # The N2589 ledger entry is shared by all
        # five bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587).
        self.assertIn(
            'Map.hasTag(String)',
            ledger['N2589']['java_method'],
        )
        self.assertIn(
            'source_map_has_tag_state_input.name',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_has_tag_state_input.tags',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_has_tag_state_result.has_tag',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_has_tag_state',
            ledger['N2589']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapHasTagProof',
            ledger['N2589']['runtime_proof'],
        )
        for name in [
            'test_c08_map_has_tag_registration',
            'test_all_c08_map_has_tag_input_evidence_is_exact',
            'test_map_has_tag_state',
            'test_reference_graph_and_actual_c08_map_has_tag',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2589']['tests'])
        for symbol_name in [
            'source_map_has_tag_state_input.name',
            'source_map_has_tag_state_input.tags',
            'source_map_has_tag_state_result.has_tag',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_has_tag_state'))
        self.assertTrue(ledger['N2589']['deferred_exprs'])

    def test_all_c08_map_has_tag_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_has_tag_state_input.name',
            'source_map_has_tag_state_input.tags',
            'source_map_has_tag_state_result.has_tag',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_has_tag_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2589']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_has_tag_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.hasTag(String) (Map.java:156-158) is
        # true exactly when the key exists AND its
        # value is not empty after trimming
        # whitespace from both ends. Java
        # short-circuits on &&, so .trim() only runs
        # when the key exists; GD `and`
        # short-circuits the same way, so
        # strip_edges() never runs on a missing key.
        # strip_edges() is the GD spelling of Java
        # .trim() (main-thread decision). This slice
        # ports ONLY hasTag(String): it does NOT
        # touch name() / author() / description() /
        # tag(String) (Map.java:128-154, the other
        # four N2589 methods).
        self.assertIn('static func source_map_has_tag_state(name: String, tags: Dictionary) -> Dictionary:', map_state)
        self.assertIn('return {"has_tag": tags.has(name) and str(tags[name]).strip_edges() != ""}', map_state)
        # Placement: hasTag() is the LAST function in
        # the new GD home SourceMapState.gd, in Java
        # order name -> author -> description -> tag
        # -> hasTag (callees stand AFTER their
        # callers, mirroring Map.java).
        self.assertLess(
            map_state.index('static func source_map_tag_state('),
            map_state.index('static func source_map_has_tag_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the full truth table of
        # present / missing / empty / whitespace-only
        # values, that hasTag() checks the key it is
        # given (not another key), and that the
        # result is a real bool (TYPE_BOOL, not int
        # -- the N2583 lesson: bool != int is a
        # script error in GDScript 4.6).
        proof = HAS_TAG_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_has_tag(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapHasTagProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_HAS_TAG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
