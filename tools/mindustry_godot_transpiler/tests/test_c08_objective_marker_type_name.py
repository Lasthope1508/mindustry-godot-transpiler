import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OBJECTIVES_STATE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ObjectiveMarkerTypeNameProof.gd'

PROOF_KEYS = ['type_name_localized', 'type_name_fallback', 'type_name_all_occurrences', 'type_name_empty_localized', 'type_name_case_preserved', 'type_name_returns_one_key_envelope', 'type_name_deterministic', 'type_name_stateless_across_calls']

EXPECTED_EXPRS = ['        public String typeName(){', '            String className = getClass().getSimpleName().replace("Marker", "");', '            return Core.bundle == null ? className : Core.bundle.get("marker." + className.toLowerCase() + ".name", className);', '    public static abstract class ObjectiveMarker implements JsonSerializable, Serializable{']


class C08ObjectiveMarkerTypeNameTests(unittest.TestCase):
    def test_c08_objective_marker_type_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.ObjectiveMarker.typeName()
        # (MapObjectives.java:773-776) is one of the
        # six bundled game/objectives methods of
        # N2658 (batch C8-36 SLOT-B7, Tier B,
        # canonical-only). Marker variant; the
        # Objective variant was ported N2636 --
        # decl-share only, NOT a twin (the return
        # line with the "marker." prefix is 0-hit
        # in ledger exact_exprs). Frame: the
        # frame hands the class simple name plus
        # the localized-or-null bundle value.
        self.assertIn(
            'MapObjectives.ObjectiveMarker.typeName()',
            ledger['N2658']['java_method'],
        )
        for symbol_name in ['source_map_objectives_objective_marker_type_name_state_input.class_simple_name', 'source_map_objectives_objective_marker_type_name_state_input.localized', 'source_map_objectives_objective_marker_type_name_state_result.type_name']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2658']['source_symbols'],
                )
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_objective_marker_type_name_state',
            ledger['N2658']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ObjectiveMarkerTypeNameProof',
            ledger['N2658']['runtime_proof'],
        )
        for name in ['test_c08_objective_marker_type_name_registration', 'test_all_c08_objective_marker_type_name_input_evidence_is_exact', 'test_objective_marker_type_name_state', 'test_reference_graph_and_actual_c08_objective_marker_type_name']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2658']['tests'])
        for symbol_name in ['source_map_objectives_objective_marker_type_name_state_input.class_simple_name', 'source_map_objectives_objective_marker_type_name_state_input.localized', 'source_map_objectives_objective_marker_type_name_state_result.type_name']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_type_name_state'))
        self.assertTrue(ledger['N2658']['deferred_exprs'])

    def test_all_c08_objective_marker_type_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_objectives_objective_marker_type_name_state_input.class_simple_name', 'source_map_objectives_objective_marker_type_name_state_input.localized', 'source_map_objectives_objective_marker_type_name_state_result.type_name']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_type_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2658']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_objective_marker_type_name_state(self):
        objectives_state = OBJECTIVES_STATE.read_text(encoding='utf-8')
        # MapObjectives.ObjectiveMarker.typeName()
        # (MapObjectives.java:773-776): the marker
        # type name strips "Marker" from the class
        # simple name unless the bundle hands a
        # localized value. After the last objective
        # text function (Java 730) in Java order.
        for line in ['static func source_map_objectives_objective_marker_type_name_state(class_simple_name: String, localized: Variant) -> Dictionary:', 'return {"type_name": localized if localized != null else class_simple_name.replace("Marker", "")}']:
            with self.subTest(line=line):
                self.assertIn(line, objectives_state)
        # Placement: marker typeName sits after the
        # destroy-core text function and before
        # fetchText (Java 778).
        self.assertLess(
            objectives_state.index('static func source_map_objectives_destroy_core_objective_text_state('),
            objectives_state.index('static func source_map_objectives_objective_marker_type_name_state('),
        )
        self.assertLess(
            objectives_state.index('static func source_map_objectives_objective_marker_type_name_state('),
            objectives_state.index('static func source_map_objectives_objective_marker_fetch_text_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_objective_marker_type_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ObjectiveMarkerTypeNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_OBJECTIVE_MARKER_TYPE_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
