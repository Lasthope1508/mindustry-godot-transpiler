import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
MOD_LISTING_TO_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModListingToStringProof.gd'

PROOF_KEYS = [
    'to_string_starts_with_mod_listing',
    'to_string_contains_repo',
    'to_string_contains_all_fields',
    'to_string_contains_bools_and_stars',
    'to_string_ends_with_brace',
    'to_string_exact_full',
    'to_string_returns_string',
    'to_string_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public String toString(){',
    '        return "ModListing{" +',
    'public class ModListing{',
]

INPUT_SYMBOLS = [
    'source_mod_listing_to_string_state_input.repo',
    'source_mod_listing_to_string_state_input.name',
    'source_mod_listing_to_string_state_input.internal_name',
    'source_mod_listing_to_string_state_input.author',
    'source_mod_listing_to_string_state_input.last_updated',
    'source_mod_listing_to_string_state_input.description',
    'source_mod_listing_to_string_state_input.min_game_version',
    'source_mod_listing_to_string_state_input.has_scripts',
    'source_mod_listing_to_string_state_input.has_java',
    'source_mod_listing_to_string_state_input.stars',
    'source_mod_listing_to_string_state_result.to_string',
]


class C08ModListingToStringTests(unittest.TestCase):
    def test_c08_mod_listing_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ModListing.toString() (ModListing.java:11-24) is the sixth
        # of the six bundled methods of N2627 (C8-28 SLOT-B6,
        # Tier B -- Sector.name + Planet.getLastSector +
        # World.getQuadBounds + PayloadSeq.contains(Seq) +
        # ModMeta.getMinMajor + ModListing.toString):
        #     public String toString(){
        #         return "ModListing{" +
        #         "repo='" + repo + '\'' +
        #         ", name='" + name + '\'' +
        #         ", internalName='" + internalName + '\'' +
        #         ", author='" + author + '\'' +
        #         ", lastUpdated='" + lastUpdated + '\'' +
        #         ", description='" + description + '\'' +
        #         ", minGameVersion='" + minGameVersion + '\'' +
        #         ", hasScripts=" + hasScripts +
        #         ", hasJava=" + hasJava +
        #         ", stars=" + stars +
        #         '}';
        #     }
        # on `public class ModListing` (ModListing.java).
        # The N2627 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626).
        self.assertIn(
            'ModListing.toString()',
            ledger['N2627']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2627']['source_symbols'])
        self.assertIn(
            'SourceModsState.source_mod_listing_to_string_state',
            ledger['N2627']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModListingToStringProof',
            ledger['N2627']['runtime_proof'],
        )
        for name in [
            'test_c08_mod_listing_to_string_registration',
            'test_all_c08_mod_listing_to_string_input_evidence_is_exact',
            'test_mod_listing_to_string_state',
            'test_reference_graph_and_actual_c08_mod_listing_to_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2627']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_listing_to_string_state'))
        self.assertTrue(ledger['N2627']['deferred_exprs'])

    def test_all_c08_mod_listing_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_listing_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ModListing.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2627']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_listing_to_string_state(self):
        mods_state = MODS_STATE.read_text(encoding='utf-8')
        # ModListing.toString() (ModListing.java:11-24)
        #         return "ModListing{" +
        #         "repo='" + repo + '\'' +
        #         ", name='" + name + '\'' +
        #         ", internalName='" + internalName + '\'' +
        #         ", author='" + author + '\'' +
        #         ", lastUpdated='" + lastUpdated + '\'' +
        #         ", description='" + description + '\'' +
        #         ", minGameVersion='" + minGameVersion + '\'' +
        #         ", hasScripts=" + hasScripts +
        #         ", hasJava=" + hasJava +
        #         ", stars=" + stars +
        #         '}';
        # A pure concatenation of the ten toString fields in Java
        # order; the other ModListing fields (iosCompatible,
        # legacyCompatible, contentTypes) are NOT in the Java body.
        self.assertIn('static func source_mod_listing_to_string_state(repo: String, name: String, internal_name: String, author: String, last_updated: String, description: String, min_game_version: String, has_scripts: bool, has_java: bool, stars: int) -> Dictionary:', mods_state)
        self.assertIn('"ModListing{repo=\'" + repo + "\', name=\'" + name + "\', internalName=\'" + internal_name + "\', author=\'" + author + "\', lastUpdated=\'" + last_updated + "\', description=\'" + description + "\', minGameVersion=\'" + min_game_version + "\', hasScripts=" + str(has_scripts).to_lower() + ", hasJava=" + str(has_java).to_lower() + ", stars=" + str(stars) + "}"', mods_state)
        # Placement: toString sits after getMinMajor in the Mods
        # family file.
        self.assertLess(
            mods_state.index('static func source_mod_meta_get_min_major_state('),
            mods_state.index('static func source_mod_listing_to_string_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = MOD_LISTING_TO_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_listing_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModListingToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_LISTING_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
