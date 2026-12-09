import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesGetPropertyLocaleProof.gd'

PROOF_KEYS = ['property_locale_hit', 'property_english_fallback', 'property_missing_marker', 'property_is_string', 'property_returns_one_key_envelope', 'property_result_has_property_key', 'property_deterministic', 'property_stateless_across_calls']

EXPECTED_EXPRS = ['    private String getProperty(String locale, String key){', '        if(!containsProperty(locale, key)){', '            if(containsProperty("en", key)) return get("en").get(key);', '            return "???" + key + "???";', '        return get(locale).get(key);', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']


class C08MapLocalesGetPropertyLocaleTests(unittest.TestCase):
    def test_c08_map_locales_get_property_locale_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapLocales.getProperty(String, String)
        # (MapLocales.java:56-61) is one of the six
        # bundled maps/type compute methods of N2656
        # (batch C8-36 SLOT-B5, Tier B, MIRROR).
        # Private in Java -- ported as a GD function
        # anyway, like other private delegates before
        # it. Frame: the explicit-locale fallback chain
        # on precomputed strings (locale, then English,
        # else "???" + key + "???") -- no bundle branch,
        # unlike the 1-arg overload. NOT a twin of the
        # 1-arg getProperty: different decl, different
        # body (no bundle fallback), different GD symbol
        # (the `_locale` suffix).
        self.assertIn(
            'MapLocales.getProperty(String, String)',
            ledger['N2656']['java_method'],
        )
        for symbol_name in ['source_map_locales_get_property_locale_state_input.in_locale', 'source_map_locales_get_property_locale_state_input.locale_value', 'source_map_locales_get_property_locale_state_input.in_english', 'source_map_locales_get_property_locale_state_input.english_value', 'source_map_locales_get_property_locale_state_input.key', 'source_map_locales_get_property_locale_state_result.property']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2656']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_map_locales_get_property_locale_state',
            ledger['N2656']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapLocalesGetPropertyLocaleProof',
            ledger['N2656']['runtime_proof'],
        )
        for name in ['test_c08_map_locales_get_property_locale_registration', 'test_all_c08_map_locales_get_property_locale_input_evidence_is_exact', 'test_map_locales_get_property_locale_state', 'test_reference_graph_and_actual_c08_map_locales_get_property_locale']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2656']['tests'])
        for symbol_name in ['source_map_locales_get_property_locale_state_input.in_locale', 'source_map_locales_get_property_locale_state_input.locale_value', 'source_map_locales_get_property_locale_state_input.in_english', 'source_map_locales_get_property_locale_state_input.english_value', 'source_map_locales_get_property_locale_state_input.key', 'source_map_locales_get_property_locale_state_result.property']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_get_property_locale_state'))
        self.assertTrue(ledger['N2656']['deferred_exprs'])

    def test_all_c08_map_locales_get_property_locale_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_locales_get_property_locale_state_input.in_locale', 'source_map_locales_get_property_locale_state_input.locale_value', 'source_map_locales_get_property_locale_state_input.in_english', 'source_map_locales_get_property_locale_state_input.english_value', 'source_map_locales_get_property_locale_state_input.key', 'source_map_locales_get_property_locale_state_result.property']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_get_property_locale_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2656']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_get_property_locale_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # MapLocales.getProperty(String, String)
        # (MapLocales.java:56-61): the explicit-locale
        # fallback chain -- locale, then English, else
        # the "???" marker. The frame carries the two
        # lookups precomputed. Third of the six N2656
        # bundled methods (Java 56), after the 1-arg
        # getProperty (Java 47) in Java order.
        for line in ['static func source_map_locales_get_property_locale_state(in_locale: bool, locale_value: String, in_english: bool, english_value: String, key: String) -> Dictionary:', 'return {"property": english_value}', 'return {"property": "???" + key + "???"}', 'return {"property": locale_value}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: the 2-arg getProperty sits after the
        # 1-arg getProperty and before containsProperty.
        self.assertLess(
            content_registry_state.index('static func source_map_locales_get_property_state('),
            content_registry_state.index('static func source_map_locales_get_property_locale_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_map_locales_get_property_locale_state('),
            content_registry_state.index('static func source_map_locales_contains_property_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_get_property_locale(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesGetPropertyLocaleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_GET_PROPERTY_LOCALE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
