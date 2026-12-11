import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesContainsPropertyLocaleProof.gd'

PROOF_KEYS = ['map_locales_contains_property_locale_hit', 'map_locales_contains_property_locale_missing_key', 'map_locales_contains_property_locale_missing_locale', 'map_locales_contains_property_locale_empty', 'map_locales_contains_property_locale_no_english_fallback', 'map_locales_contains_property_locale_result_keys', 'map_locales_contains_property_locale_bool_type', 'map_locales_contains_property_locale_deterministic']

EXPECTED_EXPRS = ['    private boolean containsProperty(String locale, String key){', '        if(!containsKey(locale)) return false;', '        return get(locale).containsKey(key);']

INPUT_SYMBOLS = ['source_map_locales_contains_property_locale_input.locales', 'source_map_locales_contains_property_locale_input.locale', 'source_map_locales_contains_property_locale_input.key', 'source_map_locales_contains_property_locale_result.contains']


class C08MapLocalesContainsPropertyLocaleTests(unittest.TestCase):
    def test_c08_map_locales_contains_property_locale_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapLocales.containsProperty(String, String)', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_map_locales_contains_property_locale_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08MapLocalesContainsPropertyLocaleProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_map_locales_contains_property_locale_registration', 'test_all_c08_map_locales_contains_property_locale_input_evidence_is_exact', 'test_map_locales_contains_property_locale_state', 'test_reference_graph_and_actual_c08_map_locales_contains_property_locale']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_contains_property_locale_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_map_locales_contains_property_locale_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_contains_property_locale_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_contains_property_locale_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_locales_contains_property_state('), state_text.index('static func source_map_locales_contains_property_locale_state('))
        self.assertLess(state_text.index('static func source_map_locales_contains_property_locale_state('), state_text.index('static func source_map_locales_get_formatted_state('))
        self.assertIn('static func source_map_locales_contains_property_locale_state(locales: Dictionary, locale: String, key: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_contains_property_locale(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesContainsPropertyLocaleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_CONTAINS_PROPERTY_LOCALE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
