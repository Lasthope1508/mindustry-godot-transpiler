import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OBJECTIVES_STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ObjectiveMarkerFetchTextProof.gd'

PROOF_KEYS = ['fetch_null_empty', 'fetch_plain_formatted', 'fetch_mobile_variant', 'fetch_mobile_base_fallback', 'fetch_mobile_bundle_fallback', 'fetch_non_mobile', 'fetch_returns_one_key_envelope', 'fetch_deterministic']

EXPECTED_EXPRS = ['        public static String fetchText(String text){', '            if(text == null) return "";', '            if(text.startsWith("@")){', '                String key = text.substring(1);', '                return UI.formatIcons(out);', '    public static abstract class ObjectiveMarker implements JsonSerializable, Serializable{']


class C08ObjectiveMarkerFetchTextTests(unittest.TestCase):
    def test_c08_objective_marker_fetch_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.ObjectiveMarker.fetchText(String)
        # (MapObjectives.java:778-802) is one of the six
        # bundled game/objectives methods of N2658
        # (batch C8-36 SLOT-B7, Tier B,
        # canonical-only). Static. Locale/bundle
        # fallback chain + UI.formatIcons (ported
        # N2641). Frame: the locale/bundle
        # resolution hands precomputed strings;
        # GD picks per the chain and applies
        # formatIcons via SourceUIState (N2641).
        self.assertIn(
            'MapObjectives.ObjectiveMarker.fetchText(String)',
            ledger['N2658']['java_method'],
        )
        for symbol_name in ['source_map_objectives_objective_marker_fetch_text_state_input.text', 'source_map_objectives_objective_marker_fetch_text_state_input.mobile', 'source_map_objectives_objective_marker_fetch_text_state_input.mobile_variant', 'source_map_objectives_objective_marker_fetch_text_state_input.base_variant', 'source_map_objectives_objective_marker_fetch_text_state_input.bundle_mobile', 'source_map_objectives_objective_marker_fetch_text_state_input.bundle_base', 'source_map_objectives_objective_marker_fetch_text_state_input.icon_codes', 'source_map_objectives_objective_marker_fetch_text_state_input.unicode_strs', 'source_map_objectives_objective_marker_fetch_text_state_result.text']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2658']['source_symbols'],
                )
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_objective_marker_fetch_text_state',
            ledger['N2658']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ObjectiveMarkerFetchTextProof',
            ledger['N2658']['runtime_proof'],
        )
        for name in ['test_c08_objective_marker_fetch_text_registration', 'test_all_c08_objective_marker_fetch_text_input_evidence_is_exact', 'test_objective_marker_fetch_text_state', 'test_reference_graph_and_actual_c08_objective_marker_fetch_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2658']['tests'])
        for symbol_name in ['source_map_objectives_objective_marker_fetch_text_state_input.text', 'source_map_objectives_objective_marker_fetch_text_state_input.mobile', 'source_map_objectives_objective_marker_fetch_text_state_input.mobile_variant', 'source_map_objectives_objective_marker_fetch_text_state_input.base_variant', 'source_map_objectives_objective_marker_fetch_text_state_input.bundle_mobile', 'source_map_objectives_objective_marker_fetch_text_state_input.bundle_base', 'source_map_objectives_objective_marker_fetch_text_state_input.icon_codes', 'source_map_objectives_objective_marker_fetch_text_state_input.unicode_strs', 'source_map_objectives_objective_marker_fetch_text_state_result.text']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_fetch_text_state'))
        self.assertTrue(ledger['N2658']['deferred_exprs'])

    def test_all_c08_objective_marker_fetch_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_objectives_objective_marker_fetch_text_state_input.text', 'source_map_objectives_objective_marker_fetch_text_state_input.mobile', 'source_map_objectives_objective_marker_fetch_text_state_input.mobile_variant', 'source_map_objectives_objective_marker_fetch_text_state_input.base_variant', 'source_map_objectives_objective_marker_fetch_text_state_input.bundle_mobile', 'source_map_objectives_objective_marker_fetch_text_state_input.bundle_base', 'source_map_objectives_objective_marker_fetch_text_state_input.icon_codes', 'source_map_objectives_objective_marker_fetch_text_state_input.unicode_strs', 'source_map_objectives_objective_marker_fetch_text_state_result.text']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_fetch_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2658']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_objective_marker_fetch_text_state(self):
        objectives_state = OBJECTIVES_STATE.read_text(encoding='utf-8')
        # MapObjectives.ObjectiveMarker.fetchText(String)
        # (MapObjectives.java:778-802): static; null
        # text returns ""; "@"-prefixed text resolves
        # through the mobile/base/bundle chain and
        # gets formatIcons; plain text gets
        # formatIcons directly. After typeName
        # (Java 773) in Java order.
        for line in ['static func source_map_objectives_objective_marker_fetch_text_state(text: Variant, mobile: bool, mobile_variant: Variant, base_variant: Variant, bundle_mobile: String, bundle_base: String, icon_codes: Dictionary, unicode_strs: Dictionary) -> Dictionary:', 'return {"text": ""}', 'SourceUIState.source_ui_format_icons_state(out, icon_codes, unicode_strs).get("formatted")']:
            with self.subTest(line=line):
                self.assertIn(line, objectives_state)
        # Placement: fetchText sits after typeName.
        self.assertLess(
            objectives_state.index('static func source_map_objectives_objective_marker_type_name_state('),
            objectives_state.index('static func source_map_objectives_objective_marker_fetch_text_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_objective_marker_fetch_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ObjectiveMarkerFetchTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_OBJECTIVE_MARKER_FETCH_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
