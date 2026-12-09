import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectiveTypeNameProof.gd'

PROOF_KEYS = ['map_objective_type_name_localized', 'map_objective_type_name_fallback', 'map_objective_type_name_no_suffix', 'map_objective_type_name_replace_all', 'map_objective_type_name_is_string', 'map_objective_type_name_idempotent', 'map_objective_type_name_result_has_key', 'map_objective_type_name_result_size_one']

EXPECTED_EXPRS = ['        public String typeName(){', '            return Core.bundle == null ? className : Core.bundle.get("objective." + className.toLowerCase() + ".name", className);', '            String className = getClass().getSimpleName().replace("Objective", "");', '    public static abstract class MapObjective implements Serializable{']

INPUT_SYMBOLS = ['source_map_objective_type_name_input.class_simple_name', 'source_map_objective_type_name_input.localized', 'source_map_objective_type_name_result.type_name']


class C08MapObjectiveTypeNameTests(unittest.TestCase):
    def test_c08_map_objective_type_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.MapObjective.typeName() (core/src/mindustry/game/MapObjectives.java) is one of the fifteen
        # bundled methods of N2636 (batch C8-32,
        # C8-29 SLOT-A18, Tier A,
        # draft section 1 -- the MapObjective base + toString bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2636 ports MapObjectives.MapObjective.isCompleted(), MapObjectives.MapObjective.qualified(), MapObjectives.MapObjective.text(), MapObjectives.MapObjective.details(), MapObjectives.MapObjective.typeName(), MapObjectives.ResearchObjective.toString(), MapObjectives.ProduceObjective.toString(), MapObjectives.ItemObjective.toString(), MapObjectives.CoreItemObjective.toString(), MapObjectives.BuildCountObjective.toString(), MapObjectives.UnitCountObjective.toString(), MapObjectives.DestroyUnitsObjective.toString(), MapObjectives.TimerObjective.toString(), MapObjectives.DestroyBlockObjective.toString(), MapObjectives.DestroyBlocksObjective.toString()):
        # public String typeName(){
        # return Core.bundle == null ? className : Core.bundle.get("objective." + className.toLowerCase() + ".name", className);
        # The N2636 ledger entry is shared by all fifteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635).
        self.assertIn(
            'MapObjectives.MapObjective.typeName()',
            ledger['N2636']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2636']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_map_objective_type_name_state',
            ledger['N2636']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapObjectiveTypeNameProof',
            ledger['N2636']['runtime_proof'],
        )
        for name in ['test_c08_map_objective_type_name_registration', 'test_all_c08_map_objective_type_name_input_evidence_is_exact', 'test_map_objective_type_name_state', 'test_reference_graph_and_actual_c08_map_objective_type_name']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2636']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_type_name_state'))
        self.assertTrue(ledger['N2636']['deferred_exprs'])

    def test_all_c08_map_objective_type_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_map_objective_type_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2636']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objective_type_name_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # MapObjectives.MapObjective.typeName() (core/src/mindustry/game/MapObjectives.java)
        # Frame: Core.bundle == null is the headless no-bundle branch; the frame hands localized-or-null.
        for line in [
'static func source_map_objectives_map_objective_type_name_state(class_simple_name: String, localized: Variant) -> Dictionary:', '\treturn {"type_name": localized if localized != null else class_simple_name.replace("Objective", "")}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_map_objectives_map_objective_details_state("),
            state.index("static func source_map_objectives_map_objective_type_name_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objective_type_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectiveTypeNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVE_TYPE_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
