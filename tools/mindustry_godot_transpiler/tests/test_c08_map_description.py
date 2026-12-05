import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
DESCRIPTION_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapDescriptionProof.gd'

PROOF_KEYS = [
    'description_present_returns_value',
    'description_missing_returns_unknown',
    'description_empty_returns_unknown',
    'description_whitespace_returns_unknown',
    'description_uses_own_key',
    'description_returns_one_key_envelope',
    'description_returns_string',
    'description_deterministic',
]

EXPECTED_EXPRS = [
    '    public String description(){',
    '        return tag("description");',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapDescriptionTests(unittest.TestCase):
    def test_c08_map_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.description() (Map.java:136-138) is the
        # third of the five bundled methods of N2589
        # (C8-22 BACKUP-D, the Map tag-chain: name/
        # author/description delegate into tag(String),
        # tag delegates into hasTag(String)):
        #     public String description(){
        #         return tag("description");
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
            'Map.description()',
            ledger['N2589']['java_method'],
        )
        self.assertIn(
            'source_map_description_state_input.tags',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_description_state_input.unknown_text',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_description_state_result.description',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_description_state',
            ledger['N2589']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapDescriptionProof',
            ledger['N2589']['runtime_proof'],
        )
        for name in [
            'test_c08_map_description_registration',
            'test_all_c08_map_description_input_evidence_is_exact',
            'test_map_description_state',
            'test_reference_graph_and_actual_c08_map_description',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2589']['tests'])
        for symbol_name in [
            'source_map_description_state_input.tags',
            'source_map_description_state_input.unknown_text',
            'source_map_description_state_result.description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_description_state'))
        self.assertTrue(ledger['N2589']['deferred_exprs'])

    def test_all_c08_map_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_description_state_input.tags',
            'source_map_description_state_input.unknown_text',
            'source_map_description_state_result.description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2589']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_description_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.description() (Map.java:136-138)
        # delegates into tag("description")
        # (Map.java:152-154), which falls back to the
        # precomputed bundle value "Unknown"
        # (bundle.properties:456) when the
        # "description" tag is missing, empty or
        # whitespace-only. This slice ports ONLY
        # description(): it does NOT touch name() /
        # author() / tag(String) / hasTag(String)
        # (Map.java:128-134, 152-158, the other four
        # N2589 methods).
        self.assertIn('static func source_map_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:', map_state)
        self.assertIn('return {"description": source_map_tag_state("description", tags, unknown_text)["tag"]}', map_state)
        # Placement: description() sits after author()
        # and before tag() in the new GD home
        # SourceMapState.gd, in Java order name ->
        # author -> description -> tag -> hasTag
        # (callees stand AFTER their callers,
        # mirroring Map.java).
        self.assertLess(
            map_state.index('static func source_map_author_state('),
            map_state.index('static func source_map_description_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_description_state('),
            map_state.index('static func source_map_tag_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the present value, the
        # "Unknown" fallback on missing / empty /
        # whitespace-only tags, and that description()
        # uses its own "description" key (not
        # name/author).
        proof = DESCRIPTION_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
