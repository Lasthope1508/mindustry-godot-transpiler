import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DestroyBlocksObjectiveProgressProof.gd'

PROOF_KEYS = ['progress_value', 'progress_is_int', 'progress_idempotent', 'progress_returns_int', 'progress_result_has_key', 'progress_result_size_one', 'progress_empty', 'progress_all']

EXPECTED_EXPRS = ['        public int progress(){', '                    count ++;', '    public static class DestroyBlocksObjective extends MapObjective{']

INPUT_SYMBOLS = ['source_map_objectives_destroy_blocks_objective_progress_input.destroyed', 'source_map_objectives_destroy_blocks_objective_progress_result.progress']


class C08DestroyBlocksObjectiveProgressTests(unittest.TestCase):
    def test_c08_destroy_blocks_objective_progress_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.DestroyBlocksObjective.progress() (core/src/mindustry/game/MapObjectives.java) is one of the five
        # bundled methods of N2647 (batch C8-34,
        # C8-29 SLOT-B14, Tier B,
        # the SectorInfo + objectives x5 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2647 ports SectorInfo.exportRates(), SectorInfo.anyExports(), SectorInfo.importStats(Planet), MapObjectives.DestroyBlocksObjective.progress(), MapObjectives.TimerObjective.text()):
        #         public int progress(){
        #             int count = 0;
        #             for(var pos : positions){
        #                 var build = world.build(pos.x, pos.y);
        #                 if(build == null || build.team != team || build.block != block){
        #                     count ++;
        #                 }
        #             }
        #             return count;
        #         }
        # The N2647 ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644/N2645/N2646).
        self.assertIn(
            'MapObjectives.DestroyBlocksObjective.progress()',
            ledger['N2647']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2647']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_progress_state',
            ledger['N2647']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DestroyBlocksObjectiveProgressProof',
            ledger['N2647']['runtime_proof'],
        )
        for name in ['test_c08_destroy_blocks_objective_progress_registration', 'test_all_c08_destroy_blocks_objective_progress_input_evidence_is_exact', 'test_destroy_blocks_objective_progress_state', 'test_reference_graph_and_actual_c08_destroy_blocks_objective_progress']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2647']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_progress_state'))
        self.assertTrue(ledger['N2647']['deferred_exprs'])

    def test_all_c08_destroy_blocks_objective_progress_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_progress_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2647']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_destroy_blocks_objective_progress_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # MapObjectives.DestroyBlocksObjective.progress() (MapObjectives.java:636-645):
        #         public int progress(){
        #             int count = 0;
        #             for(var pos : positions){
        #                 var build = world.build(pos.x, pos.y);
        #                 if(build == null || build.team != team || build.block != block){
        #                     count ++;
        #                 }
        #             }
        #             return count;
        #         }
        # Frame: world.build(pos.x, pos.y) is live; the
        # frame hands one precomputed bool per position
        # (true when the build is null, on the wrong team
        # or the wrong block); GD only counts the trues.
        for line in [
'static func source_map_objectives_destroy_blocks_objective_progress_state(destroyed: Array) -> Dictionary:',
'\tvar count := 0',
'\tfor flag in destroyed:',
'\t\tif flag:',
'\t\t\tcount += 1',
'\treturn {"progress": count}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_map_objectives_destroy_blocks_objective_progress_state("),
            state.index("static func source_map_objectives_destroy_blocks_objective_update_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_destroy_blocks_objective_progress(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DestroyBlocksObjectiveProgressProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DESTROY_BLOCKS_OBJECTIVE_PROGRESS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
