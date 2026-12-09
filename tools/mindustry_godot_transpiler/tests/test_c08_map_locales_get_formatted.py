import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesGetFormattedProof.gd'

PROOF_KEYS = ['formatted_one_placeholder', 'formatted_two_placeholders', 'formatted_extra_args_ignored', 'formatted_no_args_unchanged', 'formatted_is_string', 'formatted_returns_one_key_envelope', 'formatted_deterministic', 'formatted_stateless_across_calls']

EXPECTED_EXPRS = ['    public String getFormatted(String key, Object... args){', '        StringBuilder result = new StringBuilder();', '                result.append(getProperty("en", key));', '            result.append(getProperty(currentLocale(), key));', '        for(var arg : args){', '            int placeholderIndex = result.indexOf("@");', '            if(placeholderIndex == -1) break;', '            result.replace(placeholderIndex, placeholderIndex + 1, arg.toString());', '        return result.toString();', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']


class C08MapLocalesGetFormattedTests(unittest.TestCase):
    def test_c08_map_locales_get_formatted_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapLocales.getFormatted(String, Object...)
        # (MapLocales.java:73-93) is one of the six
        # bundled maps/type compute methods of N2656
        # (batch C8-36 SLOT-B5, Tier B, MIRROR).
        # Frame: the `@` template substitution on
        # precomputed strings -- the resolved property
        # pattern comes in as base_text (the
        # getProperty resolution is precomputed, and
        # the 2-arg getProperty port in this same
        # slice models it); GD replaces each "@" with
        # the next arg in order, breaking when no "@"
        # is left.
        self.assertIn(
            'MapLocales.getFormatted(String, Object...)',
            ledger['N2656']['java_method'],
        )
        for symbol_name in ['source_map_locales_get_formatted_state_input.base_text', 'source_map_locales_get_formatted_state_input.args', 'source_map_locales_get_formatted_state_result.formatted']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2656']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_map_locales_get_formatted_state',
            ledger['N2656']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapLocalesGetFormattedProof',
            ledger['N2656']['runtime_proof'],
        )
        for name in ['test_c08_map_locales_get_formatted_registration', 'test_all_c08_map_locales_get_formatted_input_evidence_is_exact', 'test_map_locales_get_formatted_state', 'test_reference_graph_and_actual_c08_map_locales_get_formatted']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2656']['tests'])
        for symbol_name in ['source_map_locales_get_formatted_state_input.base_text', 'source_map_locales_get_formatted_state_input.args', 'source_map_locales_get_formatted_state_result.formatted']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_get_formatted_state'))
        self.assertTrue(ledger['N2656']['deferred_exprs'])

    def test_all_c08_map_locales_get_formatted_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_locales_get_formatted_state_input.base_text', 'source_map_locales_get_formatted_state_input.args', 'source_map_locales_get_formatted_state_result.formatted']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_get_formatted_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2656']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_get_formatted_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # MapLocales.getFormatted(String, Object...)
        # (MapLocales.java:73-93): the `@` template
        # substitution -- each arg replaces the next
        # "@" in the resolved pattern, in order;
        # extra args are ignored once no "@" is left.
        # Fourth of the six N2656 bundled methods
        # (Java 73), after containsProperty (Java 64)
        # in Java order.
        for line in ['static func source_map_locales_get_formatted_state(base_text: String, args: Array) -> Dictionary:', 'result = result.substr(0, placeholder_index) + str(arg) + result.substr(placeholder_index + 1)', 'return {"formatted": result}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: getFormatted sits after
        # containsProperty and before currentLocale.
        self.assertLess(
            content_registry_state.index('static func source_map_locales_contains_property_state('),
            content_registry_state.index('static func source_map_locales_get_formatted_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_map_locales_get_formatted_state('),
            content_registry_state.index('static func source_map_locales_current_locale_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_get_formatted(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesGetFormattedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_GET_FORMATTED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
