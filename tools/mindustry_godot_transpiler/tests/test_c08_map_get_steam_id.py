import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
GET_STEAM_ID_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapGetSteamIDProof.gd'

PROOF_KEYS = [
    'steam_id_present_returns_value',
    'steam_id_missing_returns_null',
    'steam_id_returns_one_key_envelope',
    'steam_id_present_returns_string',
    'steam_id_missing_returns_nil',
    'steam_id_uses_steamid_key',
    'steam_id_empty_returns_empty',
    'steam_id_deterministic',
]

EXPECTED_EXPRS = [
    '    public String getSteamID(){',
    '        return tags.get("steamid");',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapGetSteamIDTests(unittest.TestCase):
    def test_c08_map_get_steam_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.getSteamID() (Map.java:161-163) is the
        # first of the four bundled methods of N2590
        # (C8-22 BACKUP-E, the Map steam family:
        # getSteamID reads the "steamid" tag raw,
        # steamTitle/steamDescription delegate into
        # name()/description(), steamTag is the
        # constant "map"):
        #     public String getSteamID(){
        #         return tags.get("steamid");
        #     }
        # The N2590 ledger entry is shared by all
        # four bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589).
        self.assertIn(
            'Map.getSteamID()',
            ledger['N2590']['java_method'],
        )
        self.assertIn(
            'source_map_get_steam_id_state_input.tags',
            ledger['N2590']['source_symbols'],
        )
        self.assertIn(
            'source_map_get_steam_id_state_result.steam_id',
            ledger['N2590']['source_symbols'],
        )
        self.assertIn(
            'SourceMapState.source_map_get_steam_id_state',
            ledger['N2590']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapGetSteamIDProof',
            ledger['N2590']['runtime_proof'],
        )
        for name in [
            'test_c08_map_get_steam_id_registration',
            'test_all_c08_map_get_steam_id_input_evidence_is_exact',
            'test_map_get_steam_id_state',
            'test_reference_graph_and_actual_c08_map_get_steam_id',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2590']['tests'])
        for symbol_name in [
            'source_map_get_steam_id_state_input.tags',
            'source_map_get_steam_id_state_result.steam_id',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_get_steam_id_state'))
        self.assertTrue(ledger['N2590']['deferred_exprs'])

    def test_all_c08_map_get_steam_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_get_steam_id_state_input.tags',
            'source_map_get_steam_id_state_result.steam_id',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_get_steam_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2590']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_get_steam_id_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.getSteamID() (Map.java:161-163) reads
        # the "steamid" tag raw -- no hasTag guard,
        # no fallback: Java tags.get("steamid")
        # returns null when the key is absent, and GD
        # Dictionary.get("steamid") returns null the
        # same way. The tags key is the lowercase
        # one word "steamid" -- never snaked to
        # "steam_id" on the tags-key side. This
        # slice ports ONLY getSteamID(): it does NOT
        # touch steamTitle() / steamDescription() /
        # steamTag() (Map.java:192-204, the other
        # three N2590 methods).
        self.assertIn('static func source_map_get_steam_id_state(tags: Dictionary) -> Dictionary:', map_state)
        self.assertIn('return {"steam_id": tags.get("steamid")}', map_state)
        # Placement: getSteamID() is the FIRST of the
        # four steam-family functions in
        # SourceMapState.gd, AFTER the N2589 tag-chain
        # family, in Java order getSteamID -> steamTitle
        # -> steamDescription -> steamTag (161 < 192
        # < 197 < 202).
        self.assertLess(
            map_state.index('static func source_map_has_tag_state('),
            map_state.index('static func source_map_get_steam_id_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_get_steam_id_state('),
            map_state.index('static func source_map_steam_title_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_get_steam_id_state('),
            map_state.index('static func source_map_steam_tag_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the present value, null on
        # a missing key, the one-key envelope, the
        # String/nil types, that the tags key is
        # "steamid" (not "steam_id"), and that an
        # empty value comes back empty (no fallback).
        proof = GET_STEAM_ID_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_get_steam_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapGetSteamIDProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_GET_STEAM_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
