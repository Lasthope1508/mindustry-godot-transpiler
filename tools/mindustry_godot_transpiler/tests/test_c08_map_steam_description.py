import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
STEAM_DESCRIPTION_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapSteamDescriptionProof.gd'

PROOF_KEYS = [
    'steam_description_present_returns_description',
    'steam_description_missing_returns_unknown',
    'steam_description_empty_returns_unknown',
    'steam_description_whitespace_returns_unknown',
    'steam_description_uses_description_key',
    'steam_description_returns_one_key_envelope',
    'steam_description_returns_string',
    'steam_description_deterministic',
]

EXPECTED_EXPRS = [
    '    public String steamDescription(){',
    '        return description();',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapSteamDescriptionTests(unittest.TestCase):
    def test_c08_map_steam_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.steamDescription() (Map.java:197-199)
        # is the third of the four bundled methods
        # of N2590 (C8-22 BACKUP-E, the Map steam
        # family):
        #     public String steamDescription(){
        #         return description();
        #     }
        # A pure delegate into description()
        # (Map.java:136-138, N2589), which falls
        # back to the precomputed bundle value
        # "Unknown" (bundle.properties:456) when
        # the "description" tag is missing, empty
        # or whitespace-only. The N2590 ledger
        # entry is shared by all four bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589).
        self.assertIn(
            'Map.steamDescription()',
            ledger['N2590']['java_method'],
        )
        self.assertIn(
            'source_map_steam_description_state_input.tags',
            ledger['N2590']['source_symbols'],
        )
        self.assertIn(
            'source_map_steam_description_state_input.unknown_text',
            ledger['N2590']['source_symbols'],
        )
        self.assertIn(
            'source_map_steam_description_state_result.steam_description',
            ledger['N2590']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_steam_description_state',
            ledger['N2590']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapSteamDescriptionProof',
            ledger['N2590']['runtime_proof'],
        )
        for name in [
            'test_c08_map_steam_description_registration',
            'test_all_c08_map_steam_description_input_evidence_is_exact',
            'test_map_steam_description_state',
            'test_reference_graph_and_actual_c08_map_steam_description',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2590']['tests'])
        for symbol_name in [
            'source_map_steam_description_state_input.tags',
            'source_map_steam_description_state_input.unknown_text',
            'source_map_steam_description_state_result.steam_description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_steam_description_state'))
        self.assertTrue(ledger['N2590']['deferred_exprs'])

    def test_all_c08_map_steam_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_steam_description_state_input.tags',
            'source_map_steam_description_state_input.unknown_text',
            'source_map_steam_description_state_result.steam_description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_steam_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2590']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_steam_description_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.steamDescription() (Map.java:197-199)
        # delegates into description()
        # (Map.java:136-138, N2589), which falls back
        # to the precomputed bundle value "Unknown"
        # (bundle.properties:456) when the
        # "description" tag is missing, empty or
        # whitespace-only. This slice ports ONLY
        # steamDescription(): it does NOT touch
        # getSteamID() / steamTitle() / steamTag()
        # (Map.java:161-163, 192-194, 202-204, the
        # other three N2590 methods).
        self.assertIn('static func source_map_steam_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:', map_state)
        self.assertIn('return {"steam_description": source_map_description_state(tags, unknown_text)["description"]}', map_state)
        # Placement: steamDescription() is the THIRD
        # of the four steam-family functions in
        # SourceMapState.gd, AFTER the N2589 tag-chain
        # family, in Java order getSteamID -> steamTitle
        # -> steamDescription -> steamTag (161 < 192
        # < 197 < 202).
        self.assertLess(
            map_state.index('static func source_map_get_steam_id_state('),
            map_state.index('static func source_map_steam_description_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_steam_title_state('),
            map_state.index('static func source_map_steam_description_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_steam_description_state('),
            map_state.index('static func source_map_steam_tag_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the present description
        # value, the "Unknown" fallback on missing /
        # empty / whitespace-only tags, and that
        # steamDescription() uses the "description"
        # key (not name).
        proof = STEAM_DESCRIPTION_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_steam_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapSteamDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_STEAM_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
