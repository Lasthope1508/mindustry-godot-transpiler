import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
STEAM_TAG_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapSteamTagProof.gd'

PROOF_KEYS = [
    'steam_tag_returns_map',
    'steam_tag_returns_one_key_envelope',
    'steam_tag_returns_string',
    'steam_tag_deterministic',
    'steam_tag_stateless_across_calls',
    'steam_tag_result_has_steam_tag_key',
    'steam_tag_is_lowercase',
    'steam_tag_not_empty',
]

EXPECTED_EXPRS = [
    '    public String steamTag(){',
    '        return "map";',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapSteamTagTests(unittest.TestCase):
    def test_c08_map_steam_tag_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.steamTag() (Map.java:202-204) is the
        # fourth of the four bundled methods of
        # N2590 (C8-22 BACKUP-E, the Map steam
        # family):
        #     public String steamTag(){
        #         return "map";
        #     }
        # A trivial-default constant: the Steam
        # publish tag is always "map". It takes no
        # params, so no input schema is upserted
        # (the N2486/N2422 zero-param contract
        # precedent). One new result symbol:
        # steam_tag. The N2590 ledger entry is
        # shared by all four bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of N1800/N1803/N1807/N2581/
        # N2582/N2583/N2584/N2585/N2586/N2587/N2589).
        self.assertIn(
            'Map.steamTag()',
            ledger['N2590']['java_method'],
        )
        self.assertIn(
            'source_map_steam_tag_state_result.steam_tag',
            ledger['N2590']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_steam_tag_state',
            ledger['N2590']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapSteamTagProof',
            ledger['N2590']['runtime_proof'],
        )
        for name in [
            'test_c08_map_steam_tag_registration',
            'test_all_c08_map_steam_tag_input_evidence_is_exact',
            'test_map_steam_tag_state',
            'test_reference_graph_and_actual_c08_map_steam_tag',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2590']['tests'])
        for symbol_name in [
            'source_map_steam_tag_state_result.steam_tag',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_steam_tag_state'))
        self.assertTrue(ledger['N2590']['deferred_exprs'])

    def test_all_c08_map_steam_tag_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_steam_tag_state_result.steam_tag',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_steam_tag_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2590']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_steam_tag_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.steamTag() (Map.java:202-204) returns
        # the CONSTANT "map" (a trivial-default: the
        # Steam publish tag is always "map"). It
        # takes no params (the N2486/N2422 zero-param
        # precedent). This slice ports ONLY
        # steamTag(): it does NOT touch getSteamID()
        # / steamTitle() / steamDescription()
        # (Map.java:161-163, 192-199, the other three
        # N2590 methods).
        self.assertIn('static func source_map_steam_tag_state() -> Dictionary:', map_state)
        self.assertIn('return {"steam_tag": "map"}', map_state)
        # Placement: steamTag() is the FOURTH (last)
        # of the four steam-family functions in
        # SourceMapState.gd, AFTER the N2589 tag-chain
        # family, in Java order getSteamID -> steamTitle
        # -> steamDescription -> steamTag (161 < 192
        # < 197 < 202).
        self.assertLess(
            map_state.index('static func source_map_has_tag_state('),
            map_state.index('static func source_map_steam_tag_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_get_steam_id_state('),
            map_state.index('static func source_map_steam_tag_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_steam_description_state('),
            map_state.index('static func source_map_steam_tag_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and
        # pins the constant "map".
        proof = STEAM_TAG_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_steam_tag(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapSteamTagProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_STEAM_TAG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
