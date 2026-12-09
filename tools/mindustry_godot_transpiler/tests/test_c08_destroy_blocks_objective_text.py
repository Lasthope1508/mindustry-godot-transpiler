import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DestroyBlocksObjectiveTextProof.gd'

PROOF_KEYS = ['destroy_blocks_objective_text_value',
'destroy_blocks_objective_text_is_string',
'destroy_blocks_objective_text_idempotent',
'destroy_blocks_objective_text_returns_string',
'destroy_blocks_objective_text_result_has_key',
'destroy_blocks_objective_text_result_size_one',
'destroy_blocks_objective_text_length',
'destroy_blocks_objective_text_passthrough',]

EXPECTED_EXPRS = ['        public String text(){',
'            return Core.bundle.format("objective.destroyblocks", progress(), positions.length, block.emoji(), block.localizedName);',
'    public static class DestroyBlocksObjective extends MapObjective{',]

INPUT_SYMBOLS = ['source_destroy_blocks_objective_text_input.formatted_text', 'source_destroy_blocks_objective_text_result.text']


class C08DestroyBlocksObjectiveTextTests(unittest.TestCase):
    def test_c08_destroy_blocks_objective_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.DestroyBlocksObjective.text() (core/src/mindustry/game/MapObjectives.java) is one of the twelve
        # bundled methods of N2638 (batch C8-32,
        # C8-29 SLOT-A20, Tier A,
        # the MapObjective text x12 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2638 ports MapObjectives.ResearchObjective.text(), MapObjectives.ProduceObjective.text(), MapObjectives.ItemObjective.text(), MapObjectives.CoreItemObjective.text(), MapObjectives.BuildCountObjective.text(), MapObjectives.UnitCountObjective.text(), MapObjectives.DestroyUnitsObjective.text(), MapObjectives.DestroyBlockObjective.text(), MapObjectives.DestroyBlocksObjective.text(), MapObjectives.CommandModeObjective.text(), MapObjectives.FlagObjective.text(), MapObjectives.DestroyCoreObjective.text()):
        # public String text(){
        # return Core.bundle.format("objective.destroyblocks", progress(), positions.length, block.emoji(), block.localizedName);
        # The N2638 ledger entry is shared by all twelve bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637).
        self.assertIn(
            'MapObjectives.DestroyBlocksObjective.text()',
            ledger['N2638']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2638']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_text_state',
            ledger['N2638']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DestroyBlocksObjectiveTextProof',
            ledger['N2638']['runtime_proof'],
        )
        for name in ['test_c08_destroy_blocks_objective_text_registration', 'test_all_c08_destroy_blocks_objective_text_input_evidence_is_exact', 'test_destroy_blocks_objective_text_state', 'test_reference_graph_and_actual_c08_destroy_blocks_objective_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2638']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_text_state'))
        self.assertTrue(ledger['N2638']['deferred_exprs'])

    def test_all_c08_destroy_blocks_objective_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2638']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_destroy_blocks_objective_text_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # MapObjectives.DestroyBlocksObjective.text() (core/src/mindustry/game/MapObjectives.java)
        # Frame: progress() sits inside the preformatted string; the frame hands the formatted string.
        for line in [
'static func source_map_objectives_destroy_blocks_objective_text_state(formatted_text: String) -> Dictionary:', '\treturn {"text": formatted_text}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index('static func source_map_objectives_destroy_block_objective_text_state('),
            state.index("static func source_map_objectives_destroy_blocks_objective_text_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_destroy_blocks_objective_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DestroyBlocksObjectiveTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DESTROY_BLOCKS_OBJECTIVE_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
