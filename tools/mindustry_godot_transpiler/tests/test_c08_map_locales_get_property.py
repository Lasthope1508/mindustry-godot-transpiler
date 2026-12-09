import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesGetPropertyProof.gd'

PROOF_KEYS = ['property_current_locale_hit', 'property_english_fallback', 'property_bundle_fallback', 'property_missing_marker', 'property_is_string', 'property_returns_one_key_envelope', 'property_deterministic', 'property_stateless_across_calls']

EXPECTED_EXPRS = ['    public String getProperty(String key){', '        if(!containsProperty(currentLocale(), key)){', '            if(containsProperty("en", key)) return get("en").get(key);', '            if(bundle.has(key)) return bundle.get(key);', '            return "???" + key + "???";', '        return get(currentLocale()).get(key);', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']


class C08MapLocalesGetPropertyTests(unittest.TestCase):
    def test_c08_map_locales_get_property_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapLocales.getProperty(String) (MapLocales.java:47-53)
        # is one of the six bundled maps/type compute
        # methods of N2656 (batch C8-36 SLOT-B5, Tier B,
        # MIRROR). Frame: the locale-fallback chain on
        # precomputed strings -- current locale, then
        # English, then the bundle, else "???" + key +
        # "???" -- never the live MapLocales.
        self.assertIn(
            'MapLocales.getProperty(String)',
            ledger['N2656']['java_method'],
        )
        for symbol_name in ['source_map_locales_get_property_state_input.in_current_locale', 'source_map_locales_get_property_state_input.current_value', 'source_map_locales_get_property_state_input.in_english', 'source_map_locales_get_property_state_input.english_value', 'source_map_locales_get_property_state_input.bundle_present', 'source_map_locales_get_property_state_input.bundle_value', 'source_map_locales_get_property_state_input.key', 'source_map_locales_get_property_state_result.property']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2656']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_map_locales_get_property_state',
            ledger['N2656']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapLocalesGetPropertyProof',
            ledger['N2656']['runtime_proof'],
        )
        for name in ['test_c08_map_locales_get_property_registration', 'test_all_c08_map_locales_get_property_input_evidence_is_exact', 'test_map_locales_get_property_state', 'test_reference_graph_and_actual_c08_map_locales_get_property']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2656']['tests'])
        for symbol_name in ['source_map_locales_get_property_state_input.in_current_locale', 'source_map_locales_get_property_state_input.current_value', 'source_map_locales_get_property_state_input.in_english', 'source_map_locales_get_property_state_input.english_value', 'source_map_locales_get_property_state_input.bundle_present', 'source_map_locales_get_property_state_input.bundle_value', 'source_map_locales_get_property_state_input.key', 'source_map_locales_get_property_state_result.property']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_get_property_state'))
        self.assertTrue(ledger['N2656']['deferred_exprs'])

    def test_all_c08_map_locales_get_property_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_locales_get_property_state_input.in_current_locale', 'source_map_locales_get_property_state_input.current_value', 'source_map_locales_get_property_state_input.in_english', 'source_map_locales_get_property_state_input.english_value', 'source_map_locales_get_property_state_input.bundle_present', 'source_map_locales_get_property_state_input.bundle_value', 'source_map_locales_get_property_state_input.key', 'source_map_locales_get_property_state_result.property']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_get_property_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2656']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_get_property_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # MapLocales.getProperty(String) (MapLocales.java:47-53):
        # the locale-fallback chain -- current locale,
        # then English, then the bundle, else the
        # "???" marker. The frame carries the two
        # lookups and the bundle value precomputed.
        # Second of the six N2656 bundled methods
        # (Java 47), after copy (Java 35) in Java order.
        for line in ['static func source_map_locales_get_property_state(in_current_locale: bool, current_value: String, in_english: bool, english_value: String, bundle_present: bool, bundle_value: String, key: String) -> Dictionary:', 'return {"property": english_value}', 'return {"property": bundle_value}', 'return {"property": "???" + key + "???"}', 'return {"property": current_value}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: getProperty (1-arg) sits after copy
        # and before the 2-arg getProperty overload.
        self.assertLess(
            content_registry_state.index('static func source_map_locales_copy_state('),
            content_registry_state.index('static func source_map_locales_get_property_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_map_locales_get_property_state('),
            content_registry_state.index('static func source_map_locales_get_property_locale_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_get_property(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesGetPropertyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_GET_PROPERTY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
