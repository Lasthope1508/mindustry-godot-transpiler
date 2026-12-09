import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
C08MapPlainDescriptionProof_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPlainDescriptionProof.gd'

PROOF_KEYS = [
    'plain_description_strips_named_color',
    'plain_description_strips_hex',
    'plain_description_strips_pop',
    'plain_description_keeps_unknown_name',
    'plain_description_keeps_trailing_bracket',
    'plain_description_escapes_double_bracket',
    'plain_description_strips_lowercase_name',
    'plain_description_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public String plainDescription(){',
    '        return Strings.stripColors(description());',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapPlainDescriptionTests(unittest.TestCase):
    def test_c08_map_plain_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.plainDescription() (Map.java:148-150) is one
        # of the four bundled methods of N2626 (C8-28
        # SLOT-B5, Tier B):
        #    public String plainDescription(){
        #        return Strings.stripColors(description());
        #    }
        # A pure delegate into arc Strings.stripColors
        # (Strings.java:190-213 + parseColorMarkup) with
        # the description() value (N2589) precomputed as
        # input. The N2626 ledger entry is shared by all
        # four bundled methods, so this test asserts its
        # own method/symbols/proof are present in the
        # combined entry (combined java_method, godot_owner
        # and runtime_proof use the "; " separator
        # precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'Map.plainDescription()',
            ledger['N2626']['java_method'],
        )
        self.assertIn(
            'source_map_plain_description_state_input.description',
            ledger['N2626']['source_symbols'],
        )
        self.assertIn(
            'source_map_plain_description_state_result.plain_description',
            ledger['N2626']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_plain_description_state',
            ledger['N2626']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapPlainDescriptionProof',
            ledger['N2626']['runtime_proof'],
        )
        for name in [
            'test_c08_map_plain_description_registration',
            'test_all_c08_map_plain_description_input_evidence_is_exact',
            'test_map_plain_description_state',
            'test_reference_graph_and_actual_c08_map_plain_description',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2626']['tests'])
        for symbol_name in [
            'source_map_plain_description_state_input.description',
            'source_map_plain_description_state_result.plain_description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_plain_description_state'))
        self.assertTrue(ledger['N2626']['deferred_exprs'])

    def test_all_c08_map_plain_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_plain_description_state_input.description',
            'source_map_plain_description_state_result.plain_description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_plain_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2626']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_plain_description_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.plainDescription() (Map.java:148-150): a
        # pure delegate into strip_colors(description)
        # -- the description value is precomputed by the
        # frame (N2589). This slice ports ONLY this
        # method among the Map plain trio.
        self.assertIn('static func source_map_plain_description_state(description: String) -> Dictionary:', map_state)
        self.assertIn('return {"plain_description": _strip_colors(description)}', map_state)
        # Placement: plainDescription (Java 148-150)
        # sits right after plainAuthor (Java 144-146)
        # and right before tag (Java 152-154) in Java
        # order.
        self.assertLess(
            map_state.index('static func source_map_plain_author_state('),
            map_state.index('static func source_map_plain_description_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_plain_description_state('),
            map_state.index('static func source_map_tag_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the proof keys below pin every
        # branch of the stripColors spec (C8-25 7.1).
        proof = C08MapPlainDescriptionProof_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_plain_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPlainDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PLAIN_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
