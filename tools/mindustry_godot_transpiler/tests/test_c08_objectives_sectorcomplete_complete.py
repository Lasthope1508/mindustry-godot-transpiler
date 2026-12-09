import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ObjectivesSectorCompleteCompleteProof.gd'

PROOF_KEYS = ['objectives_sectorcomplete_complete_basic', 'objectives_sectorcomplete_complete_second', 'objectives_sectorcomplete_complete_is_bool', 'objectives_sectorcomplete_complete_idempotent', 'objectives_sectorcomplete_complete_returns_bool', 'objectives_sectorcomplete_complete_result_has_key', 'objectives_sectorcomplete_complete_result_size_one', 'objectives_sectorcomplete_complete_false_case']

EXPECTED_EXPRS = ['        public boolean complete(){', '            return preset.sector.save != null && preset.sector.isCaptured() && preset.sector.hasBase();', '    public static class SectorComplete implements Objective{']

INPUT_SYMBOLS = ['source_objectives_sectorcomplete_complete_input.complete', 'source_objectives_sectorcomplete_complete_result.complete']


class C08ObjectivesSectorcompleteCompleteTests(unittest.TestCase):
    def test_objectives_sectorcomplete_complete_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Objectives.SectorComplete.complete() (core/src/mindustry/game/Objectives.java) is one of the fifteen
        # bundled methods of N2635 (batch C8-31,
        # C8-29 SLOT-A17, Tier A,
        # draft section 1 -- the whole old Objectives bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2635 ports Objectives.Research.complete(), Objectives.Research.display(), Objectives.Research.toString(), Objectives.Produce.complete(), Objectives.Produce.display(), Objectives.Produce.toString(), Objectives.SectorComplete.complete(), Objectives.SectorComplete.display(), Objectives.SectorComplete.toString(), Objectives.OnSector.complete(), Objectives.OnSector.display(), Objectives.OnSector.toString(), Objectives.OnPlanet.complete(), Objectives.OnPlanet.display(), Objectives.OnPlanet.toString()):
        #         public boolean complete(){
        #             return preset.sector.save != null && preset.sector.isCaptured() && preset.sector.hasBase();
        # The N2635 ledger entry is shared by all fifteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634).
        self.assertIn(
            'Objectives.SectorComplete.complete()',
            ledger['N2635']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2635']['source_symbols'])
        self.assertIn(
            'SourceObjectivesState.source_objectives_sectorcomplete_complete_state',
            ledger['N2635']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ObjectivesSectorCompleteCompleteProof',
            ledger['N2635']['runtime_proof'],
        )
        for name in ['test_c08_objectives_sectorcomplete_complete_registration', 'test_all_c08_objectives_sectorcomplete_complete_input_evidence_is_exact', 'test_c08_objectives_sectorcomplete_complete_state', 'test_reference_graph_and_actual_c08_objectives_sectorcomplete_complete']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2635']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceObjectivesState.source_objectives_sectorcomplete_complete_state'))
        self.assertTrue(ledger['N2635']['deferred_exprs'])

    def test_all_objectives_sectorcomplete_complete_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceObjectivesState.source_objectives_sectorcomplete_complete_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Objectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2635']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_objectives_sectorcomplete_complete_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # Objectives.SectorComplete.complete() (core/src/mindustry/game/Objectives.java)
        # Frame: All three conditions (save present, isCaptured, hasBase) are live; the frame folds them into one precomputed bool.
        for line in ['static func source_objectives_sectorcomplete_complete_state(complete: bool) -> Dictionary:', '\treturn {"complete": complete}']:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_objectives_produce_to_string_state("),
            state.index("static func source_objectives_sectorcomplete_complete_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_objectives_sectorcomplete_complete(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ObjectivesSectorCompleteCompleteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_OBJECTIVES_SECTOR_COMPLETE_COMPLETE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
