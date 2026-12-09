import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModMetaToStringProof.gd'

PROOF_KEYS = ['to_string_value', 'to_string_is_string', 'to_string_idempotent', 'to_string_returns_string', 'to_string_result_has_key', 'to_string_result_size_one', 'to_string_null_fields', 'to_string_texturescale']

EXPECTED_EXPRS = ['        public String toString(){', '            return "ModMeta{" +', '    public static class ModMeta{']

INPUT_SYMBOLS = ['source_mod_meta_to_string_input.name', 'source_mod_meta_to_string_input.min_game_version', 'source_mod_meta_to_string_input.display_name', 'source_mod_meta_to_string_input.author', 'source_mod_meta_to_string_input.description', 'source_mod_meta_to_string_input.subtitle', 'source_mod_meta_to_string_input.version', 'source_mod_meta_to_string_input.main', 'source_mod_meta_to_string_input.repo', 'source_mod_meta_to_string_input.dependencies_text', 'source_mod_meta_to_string_input.soft_dependencies_text', 'source_mod_meta_to_string_input.hidden', 'source_mod_meta_to_string_input.java', 'source_mod_meta_to_string_input.texturescale_text', 'source_mod_meta_to_string_input.pregenerated', 'source_mod_meta_to_string_result.to_string']


class C08ModMetaToStringTests(unittest.TestCase):
    def test_c08_mod_meta_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.ModMeta.toString() (core/src/mindustry/mod/Mods.java) is one of the five
        # bundled methods of N2644 (batch C8-33,
        # C8-29 SLOT-B11, Tier B,
        # the toString x5 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2644 ports TypeIO.BuildingBox.toString(), TypeIO.UnitBox.toString(), DataPatcher.FieldData.toString(), Mods.LoadedMod.toString(), Mods.ModMeta.toString()):
        #         public String toString(){
        #             return "ModMeta{" +
        #             "name='" + name + '\'' +
        #             ", minGameVersion='" + minGameVersion + '\'' +
        #             ", displayName='" + displayName + '\'' +
        #             ", author='" + author + '\'' +
        #             ", description='" + description + '\'' +
        #             ", subtitle='" + subtitle + '\'' +
        #             ", version='" + version + '\'' +
        #             ", main='" + main + '\'' +
        #             ", repo='" + repo + '\'' +
        #             ", dependencies=" + dependencies +
        #             ", softDependencies=" + softDependencies +
        #             ", hidden=" + hidden +
        #             ", java=" + java +
        #             ", texturescale=" + texturescale +
        #             ", pregenerated=" + pregenerated +
        #             '}';
        # The N2644 ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643).
        self.assertIn(
            'Mods.ModMeta.toString()',
            ledger['N2644']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2644']['source_symbols'])
        self.assertIn(
            'SourceModsState.source_mod_meta_to_string_state',
            ledger['N2644']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModMetaToStringProof',
            ledger['N2644']['runtime_proof'],
        )
        for name in ['test_c08_mod_meta_to_string_registration', 'test_all_c08_mod_meta_to_string_input_evidence_is_exact', 'test_mod_meta_to_string_state', 'test_reference_graph_and_actual_c08_mod_meta_to_string']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2644']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_to_string_state'))
        self.assertTrue(ledger['N2644']['deferred_exprs'])

    def test_all_c08_mod_meta_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2644']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_meta_to_string_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Mods.ModMeta.toString() (core/src/mindustry/mod/Mods.java)
        #         public String toString(){
        #             return "ModMeta{" +
        #             "name='" + name + '\'' +
        #             ", dependencies=" + dependencies +
        #             ", hidden=" + hidden +
        #             ", texturescale=" + texturescale +
        #             ", pregenerated=" + pregenerated +
        #             '}';
        # Frame: the nine String fields arrive as-is (any may
        # be null -- untyped so null passes through; Java
        # concat prints null as "null" but GD str(null) is
        # "<null>" (verified headless 2026-12-09), so each
        # field gets an explicit null ternary);
        # dependencies/softDependencies arrive
        # precomputed as their Java Seq toString text;
        # texturescale arrives preformatted as Java
        # Float.toString text (GD str(1.0) is "1" but Java
        # prints "1.0"). Bools print "true"/"false" both
        # sides (the ModListing.toString N2627 precedent).
        for line in [
'static func source_mod_meta_to_string_state(name, min_game_version, display_name, author, description, subtitle, version, main, repo, dependencies_text: String, soft_dependencies_text: String, hidden: bool, java: bool, texturescale_text: String, pregenerated: bool) -> Dictionary:',
'\treturn {"to_string": "ModMeta{name=\'" + ("null" if name == null else str(name)) + "\', minGameVersion=\'" + ("null" if min_game_version == null else str(min_game_version)) + "\', displayName=\'" + ("null" if display_name == null else str(display_name)) + "\', author=\'" + ("null" if author == null else str(author)) + "\', description=\'" + ("null" if description == null else str(description)) + "\', subtitle=\'" + ("null" if subtitle == null else str(subtitle)) + "\', version=\'" + ("null" if version == null else str(version)) + "\', main=\'" + ("null" if main == null else str(main)) + "\', repo=\'" + ("null" if repo == null else str(repo)) + "\', dependencies=" + dependencies_text + ", softDependencies=" + soft_dependencies_text + ", hidden=" + str(hidden).to_lower() + ", java=" + str(java).to_lower() + ", texturescale=" + texturescale_text + ", pregenerated=" + str(pregenerated).to_lower() + "}"}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_loaded_mod_to_string_state("),
            state.index("static func source_mod_meta_to_string_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_meta_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModMetaToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_META_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
