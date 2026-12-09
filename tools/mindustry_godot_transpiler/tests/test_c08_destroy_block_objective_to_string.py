import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DestroyBlockObjectiveToStringProof.gd'

PROOF_KEYS = ['destroy_block_objective_to_string_router', 'destroy_block_objective_to_string_conveyor', 'destroy_block_objective_to_string_point_format', 'destroy_block_objective_to_string_is_string', 'destroy_block_objective_to_string_idempotent', 'destroy_block_objective_to_string_returns_string', 'destroy_block_objective_to_string_result_has_key', 'destroy_block_objective_to_string_result_size_one']

EXPECTED_EXPRS = ['        public String toString(){', '            return "destroyBlock: " + block  + ":" + team + " " + pos;', '    public static class DestroyBlockObjective extends MapObjective{']

INPUT_SYMBOLS = ['source_destroy_block_objective_to_string_input.block_name', 'source_destroy_block_objective_to_string_input.team_name', 'source_destroy_block_objective_to_string_input.pos_x', 'source_destroy_block_objective_to_string_input.pos_y', 'source_destroy_block_objective_to_string_result.to_string']


class C08DestroyBlockObjectiveToStringTests(unittest.TestCase):
    def test_c08_destroy_block_objective_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.DestroyBlockObjective.toString() (core/src/mindustry/game/MapObjectives.java) is one of the fifteen
        # bundled methods of N2636 (batch C8-32,
        # C8-29 SLOT-A18, Tier A,
        # draft section 1 -- the MapObjective base + toString bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2636 ports MapObjectives.MapObjective.isCompleted(), MapObjectives.MapObjective.qualified(), MapObjectives.MapObjective.text(), MapObjectives.MapObjective.details(), MapObjectives.MapObjective.typeName(), MapObjectives.ResearchObjective.toString(), MapObjectives.ProduceObjective.toString(), MapObjectives.ItemObjective.toString(), MapObjectives.CoreItemObjective.toString(), MapObjectives.BuildCountObjective.toString(), MapObjectives.UnitCountObjective.toString(), MapObjectives.DestroyUnitsObjective.toString(), MapObjectives.TimerObjective.toString(), MapObjectives.DestroyBlockObjective.toString(), MapObjectives.DestroyBlocksObjective.toString()):
        # public String toString(){
        # return "destroyBlock: " + block  + ":" + team + " " + pos;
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
            'MapObjectives.DestroyBlockObjective.toString()',
            ledger['N2636']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2636']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_destroy_block_objective_to_string_state',
            ledger['N2636']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DestroyBlockObjectiveToStringProof',
            ledger['N2636']['runtime_proof'],
        )
        for name in ['test_c08_destroy_block_objective_to_string_registration', 'test_all_c08_destroy_block_objective_to_string_input_evidence_is_exact', 'test_destroy_block_objective_to_string_state', 'test_reference_graph_and_actual_c08_destroy_block_objective_to_string']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2636']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_destroy_block_objective_to_string_state'))
        self.assertTrue(ledger['N2636']['deferred_exprs'])

    def test_all_c08_destroy_block_objective_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_destroy_block_objective_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2636']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_destroy_block_objective_to_string_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # MapObjectives.DestroyBlockObjective.toString() (core/src/mindustry/game/MapObjectives.java)
        # Frame: Java Point2.toString is "(x, y)"; the frame hands the precomputed tile coordinates.
        for line in [
'static func source_map_objectives_destroy_block_objective_to_string_state(block_name: String, team_name: String, pos_x: int, pos_y: int) -> Dictionary:', '\treturn {"to_string": "destroyBlock: " + block_name + ":" + team_name + " (" + str(pos_x) + ", " + str(pos_y) + ")"}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_map_objectives_timer_objective_to_string_state("),
            state.index("static func source_map_objectives_destroy_block_objective_to_string_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_destroy_block_objective_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DestroyBlockObjectiveToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DESTROY_BLOCK_OBJECTIVE_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
