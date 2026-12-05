import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
TAG_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapTagProof.gd'

PROOF_KEYS = [
    'tag_present_returns_value',
    'tag_missing_returns_unknown',
    'tag_empty_returns_unknown',
    'tag_whitespace_returns_unknown',
    'tag_uses_given_key',
    'tag_returns_one_key_envelope',
    'tag_returns_string',
    'tag_deterministic',
]

EXPECTED_EXPRS = [
    '    public String tag(String name){',
    '        return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapTagTests(unittest.TestCase):
    def test_c08_map_tag_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.tag(String) (Map.java:152-154) is the
        # fourth of the five bundled methods of
        # N2589 (C8-22 BACKUP-D, the Map tag-chain:
        # name/author/description delegate into
        # tag(String), tag delegates into
        # hasTag(String)):
        #     public String tag(String name){
        #         return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");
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
            'Map.tag(String)',
            ledger['N2589']['java_method'],
        )
        self.assertIn(
            'source_map_tag_state_input.name',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_tag_state_input.tags',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_tag_state_input.unknown_text',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'source_map_tag_state_result.tag',
            ledger['N2589']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_tag_state',
            ledger['N2589']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapTagProof',
            ledger['N2589']['runtime_proof'],
        )
        for name in [
            'test_c08_map_tag_registration',
            'test_all_c08_map_tag_input_evidence_is_exact',
            'test_map_tag_state',
            'test_reference_graph_and_actual_c08_map_tag',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2589']['tests'])
        for symbol_name in [
            'source_map_tag_state_input.name',
            'source_map_tag_state_input.tags',
            'source_map_tag_state_input.unknown_text',
            'source_map_tag_state_result.tag',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_tag_state'))
        self.assertTrue(ledger['N2589']['deferred_exprs'])

    def test_all_c08_map_tag_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_tag_state_input.name',
            'source_map_tag_state_input.tags',
            'source_map_tag_state_input.unknown_text',
            'source_map_tag_state_result.tag',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_tag_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2589']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_tag_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.tag(String) (Map.java:152-154)
        # delegates into hasTag(name)
        # (Map.java:156-158) and falls back to the
        # PRECOMPUTED unknown_text input -- the bundle
        # VALUE "Unknown" (bundle.properties:456),
        # never the lowercase bundle KEY "unknown"
        # (that is the key passed to Core.bundle.get,
        # not the value it returns). This slice ports
        # ONLY tag(String): it does NOT touch name() /
        # author() / description() / hasTag(String)
        # (Map.java:128-138, 156-158, the other four
        # N2589 methods).
        self.assertIn('static func source_map_tag_state(name: String, tags: Dictionary, unknown_text: String) -> Dictionary:', map_state)
        self.assertIn('return {"tag": tags[name] if source_map_has_tag_state(name, tags)["has_tag"] else unknown_text}', map_state)
        # Placement: tag() sits after description()
        # and before hasTag() in the new GD home
        # SourceMapState.gd, in Java order name ->
        # author -> description -> tag -> hasTag
        # (callees stand AFTER their callers,
        # mirroring Map.java).
        self.assertLess(
            map_state.index('static func source_map_description_state('),
            map_state.index('static func source_map_tag_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_tag_state('),
            map_state.index('static func source_map_has_tag_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the present value, the
        # "Unknown" fallback on missing / empty /
        # whitespace-only tags, and that tag() uses
        # the key it is given (not a fixed key).
        proof = TAG_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_tag(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapTagProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_TAG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
