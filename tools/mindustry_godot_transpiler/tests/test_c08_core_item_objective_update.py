import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CoreItemObjectiveUpdateProof.gd'

PROOF_KEYS = ['core_item_objective_update_met', 'core_item_objective_update_above', 'core_item_objective_update_below', 'core_item_objective_update_zero_target', 'core_item_objective_update_is_bool', 'core_item_objective_update_idempotent', 'core_item_objective_update_result_has_key', 'core_item_objective_update_result_size_one']

EXPECTED_EXPRS = ['        public boolean update(){', '            return state.stats.coreItemCount.get(item) >= amount;', '    public static class CoreItemObjective extends MapObjective{']

INPUT_SYMBOLS = ['source_core_item_objective_update_input.current_count', 'source_core_item_objective_update_input.amount', 'source_core_item_objective_update_result.update']


class C08CoreItemObjectiveUpdateTests(unittest.TestCase):
    def test_c08_core_item_objective_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.CoreItemObjective.update() (core/src/mindustry/game/MapObjectives.java) is one of the fifteen
        # bundled methods of N2637 (batch C8-32,
        # C8-29 SLOT-A19, Tier A,
        # the MapObjective toString x3 + update x12 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2637 ports MapObjectives.CommandModeObjective.toString(), MapObjectives.FlagObjective.toString(), MapObjectives.DestroyCoreObjective.toString(), MapObjectives.ResearchObjective.update(), MapObjectives.ProduceObjective.update(), MapObjectives.ItemObjective.update(), MapObjectives.CoreItemObjective.update(), MapObjectives.BuildCountObjective.update(), MapObjectives.UnitCountObjective.update(), MapObjectives.DestroyUnitsObjective.update(), MapObjectives.DestroyBlockObjective.update(), MapObjectives.DestroyBlocksObjective.update(), MapObjectives.CommandModeObjective.update(), MapObjectives.FlagObjective.update(), MapObjectives.DestroyCoreObjective.update()):
        # public boolean update(){
        # return state.stats.coreItemCount.get(item) >= amount;
        # The N2637 ledger entry is shared by all fifteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636).
        self.assertIn(
            'MapObjectives.CoreItemObjective.update()',
            ledger['N2637']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2637']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_core_item_objective_update_state',
            ledger['N2637']['godot_owner'],
        )
        self.assertIn(
            '/root/C08CoreItemObjectiveUpdateProof',
            ledger['N2637']['runtime_proof'],
        )
        for name in ['test_c08_core_item_objective_update_registration', 'test_all_c08_core_item_objective_update_input_evidence_is_exact', 'test_core_item_objective_update_state', 'test_reference_graph_and_actual_c08_core_item_objective_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2637']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_core_item_objective_update_state'))
        self.assertTrue(ledger['N2637']['deferred_exprs'])

    def test_all_c08_core_item_objective_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_core_item_objective_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2637']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_core_item_objective_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # MapObjectives.CoreItemObjective.update() (core/src/mindustry/game/MapObjectives.java)
        # Frame: state.stats.coreItemCount.get(item) is live; the frame hands the precomputed count and target amount.
        for line in [
'static func source_map_objectives_core_item_objective_update_state(current_count: int, amount: int) -> Dictionary:', '\treturn {"update": current_count >= amount}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index('static func source_map_objectives_item_objective_update_state('),
            state.index("static func source_map_objectives_core_item_objective_update_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_core_item_objective_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CoreItemObjectiveUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CORE_ITEM_OBJECTIVE_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
