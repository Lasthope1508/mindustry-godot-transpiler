import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesCurrentLocaleProof.gd'

PROOF_KEYS = ['current_locale_uses_setting', 'current_locale_default_uses_language', 'current_locale_empty_setting_kept', 'current_locale_default_case_sensitive', 'current_locale_one_key_envelope', 'current_locale_result_is_string', 'current_locale_deterministic', 'current_locale_stateless_across_calls']

EXPECTED_EXPRS = ['    // To handle default locale properly', '    public static String currentLocale(){', '        String locale = settings.getString("locale");', '        if(locale.equals("default")){', '            locale = Locale.getDefault().getLanguage();', '        return locale;', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']


class C08MapLocalesCurrentLocaleTests(unittest.TestCase):
    def test_c08_map_locales_current_locale_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapLocales.currentLocale() (type/MapLocales.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'MapLocales.currentLocale()',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_map_locales_current_locale_state_input.locale_setting', 'source_map_locales_current_locale_state_input.default_language', 'source_map_locales_current_locale_state_result.locale']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_map_locales_current_locale_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapLocalesCurrentLocaleProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_map_locales_current_locale_registration', 'test_all_c08_map_locales_current_locale_input_evidence_is_exact', 'test_map_locales_current_locale_state', 'test_reference_graph_and_actual_c08_map_locales_current_locale']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_map_locales_current_locale_state_input.locale_setting', 'source_map_locales_current_locale_state_input.default_language', 'source_map_locales_current_locale_state_result.locale']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_current_locale_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_map_locales_current_locale_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_locales_current_locale_state_input.locale_setting', 'source_map_locales_current_locale_state_input.default_language', 'source_map_locales_current_locale_state_result.locale']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_current_locale_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_current_locale_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # MapLocales.currentLocale() (type/MapLocales.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_map_locales_current_locale_state(locale_setting: String, default_language: String) -> Dictionary:', state_text)
        self.assertIn('return {"locale": default_language if locale_setting == "default" else locale_setting}', state_text)
        self.assertLess(state_text.index('static func source_map_locales_contains_property_state'), state_text.index('static func source_map_locales_current_locale_state'))
        self.assertLess(state_text.index('static func source_map_locales_current_locale_state'), state_text.index('static func source_content_loader_get_last_added_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_current_locale(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesCurrentLocaleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_CURRENT_LOCALE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
