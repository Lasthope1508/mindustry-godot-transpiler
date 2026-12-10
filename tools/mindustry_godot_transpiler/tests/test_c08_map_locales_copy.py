import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesCopyProof.gd'

PROOF_KEYS = ['copy_equals_original', 'copy_deep_nested_mutation_safe', 'copy_empty_is_empty', 'copy_preserves_locale_keys', 'copy_is_dictionary', 'copy_returns_one_key_envelope', 'copy_deterministic', 'copy_stateless_across_calls']

EXPECTED_EXPRS = ['    public MapLocales copy(){', '        MapLocales out = new MapLocales();', '        for(var entry : this.entries()){', '            StringMap map = new StringMap();', '            map.putAll(entry.value);', '            out.put(entry.key, map);', '        return out;', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']


class C08MapLocalesCopyTests(unittest.TestCase):
    def test_c08_map_locales_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapLocales.copy() (MapLocales.java:35-44)
        # is one of the six bundled maps/type compute
        # methods of N2656 (batch C8-36 SLOT-B5, Tier B,
        # MIRROR). Frame: the locale maps (locale ->
        # key->value StringMap) precomputed as a
        # Dictionary; GD deep-copies with duplicate(true).
        self.assertIn(
            'MapLocales.copy()',
            ledger['N2656']['java_method'],
        )
        for symbol_name in ['source_map_locales_copy_state_input.locales', 'source_map_locales_copy_state_result.copy']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2656']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_map_locales_copy_state',
            ledger['N2656']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapLocalesCopyProof',
            ledger['N2656']['runtime_proof'],
        )
        for name in ['test_c08_map_locales_copy_registration', 'test_all_c08_map_locales_copy_input_evidence_is_exact', 'test_map_locales_copy_state', 'test_reference_graph_and_actual_c08_map_locales_copy']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2656']['tests'])
        for symbol_name in ['source_map_locales_copy_state_input.locales', 'source_map_locales_copy_state_result.copy']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_copy_state'))
        self.assertTrue(ledger['N2656']['deferred_exprs'])

    def test_all_c08_map_locales_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_locales_copy_state_input.locales', 'source_map_locales_copy_state_result.copy']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2656']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_copy_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # MapLocales.copy() (MapLocales.java:35-44):
        # a deep copy of the locale maps -- a new
        # MapLocales dict. The frame carries the
        # locale maps precomputed; GD deep-copies
        # with duplicate(true), so mutating the
        # copy never touches the original. First of
        # the six N2656 bundled methods (Java 35),
        # before getProperty (Java 47) in Java order.
        for line in ['static func source_map_locales_copy_state(locales: Dictionary) -> Dictionary:', 'return {"copy": locales.duplicate(true)}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: copy is the first MapLocales
        # function in this file -- it sits after the
        # Liquid barColor block and before getProperty.
        self.assertLess(
            content_registry_state.index('static func source_liquid_bar_color_state('),
            content_registry_state.index('static func source_map_locales_copy_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_map_locales_copy_state('),
            content_registry_state.index('static func source_map_locales_get_property_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
