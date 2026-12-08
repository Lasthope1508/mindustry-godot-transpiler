import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
MAP_LOCALES_CONTAINS_PROPERTY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesContainsPropertyProof.gd'

PROOF_KEYS = ['contains_in_current', 'contains_in_english', 'contains_in_both', 'contains_in_neither', 'contains_returns_bool_not_int', 'contains_returns_one_key_envelope', 'contains_deterministic', 'contains_result_has_key']

EXPECTED_EXPRS = [
    '    public boolean containsProperty(String key){',
    '        return containsProperty(currentLocale(), key) || containsProperty("en", key);',
    'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{',
]

INPUT_SYMBOLS = ['source_map_locales_contains_property_state_input.in_current_locale', 'source_map_locales_contains_property_state_input.in_english', 'source_map_locales_contains_property_state_result.contains']


class C08MapLocalesContainsPropertyTests(unittest.TestCase):
    def test_c08_map_locales_contains_property_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapLocales.containsProperty(String) (MapLocales.java:64-65) is the
        # second of the seven bundled methods of N2629 (C8-28 SLOT-A11, Tier A, draft section 4 --
        # the whole mixed-singles bundle bundles into
        # one slice number: same frame style, mirror
        # java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
        #     public boolean containsProperty(String key){
        #         return containsProperty(currentLocale(), key) || containsProperty("en", key);
        # on `public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{` (MapLocales.java).
        # The N2629 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628).
        self.assertIn(
            'MapLocales.containsProperty(String)',
            ledger['N2629']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2629']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_map_locales_contains_property_state',
            ledger['N2629']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapLocalesContainsPropertyProof',
            ledger['N2629']['runtime_proof'],
        )
        for name in [
            'test_c08_map_locales_contains_property_registration',
            'test_all_c08_map_locales_contains_property_input_evidence_is_exact',
            'test_map_locales_contains_property_state',
            'test_reference_graph_and_actual_c08_map_locales_contains_property',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2629']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_contains_property_state'))
        self.assertTrue(ledger['N2629']['deferred_exprs'])

    def test_all_c08_map_locales_contains_property_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_contains_property_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2629']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_contains_property_state(self):
        content_registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # MapLocales.containsProperty(String) (MapLocales.java:64-65)
        #         return containsProperty(currentLocale(), key) || containsProperty("en", key);
        # A pure OR over two precomputed bools: the key is
        # present in the current locale bundle or in the
        # English fallback bundle.
        for line in ['static func source_map_locales_contains_property_state(in_current_locale: bool, in_english: bool) -> Dictionary:', 'return {"contains": in_current_locale or in_english}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: containsProperty is the first MapLocales
        # function in this file -- it sits after the Liquid
        # barColor block and before the ContentLoader block.
        self.assertLess(
            content_registry_state.index('static func source_liquid_bar_color_state('),
            content_registry_state.index('static func source_map_locales_contains_property_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_map_locales_contains_property_state('),
            content_registry_state.index('static func source_content_loader_get_last_added_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = MAP_LOCALES_CONTAINS_PROPERTY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_contains_property(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesContainsPropertyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_CONTAINS_PROPERTY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
