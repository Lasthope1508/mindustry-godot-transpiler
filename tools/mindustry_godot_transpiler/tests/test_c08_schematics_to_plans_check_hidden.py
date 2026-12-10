import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCHEMATIC_STATE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsToPlansCheckHiddenProof.gd'

PROOF_KEYS = ['plans_check_hidden_false_keeps_hidden', 'plans_check_hidden_true_removes_hidden', 'plans_core_kept_when_hidden', 'plans_locked_removed_even_when_visible', 'plans_sorted_by_priority_desc', 'plans_tie_keeps_tile_order', 'plans_returns_one_key_envelope', 'plans_deterministic']

EXPECTED_EXPRS = ['    public Seq<BuildPlan> toPlans(Schematic schem, int x, int y, boolean checkHidden){', '        return schem.tiles.map(t -> new BuildPlan(t.x + x - schem.width/2, t.y + y - schem.height/2, t.rotation, t.block, t.config))', '            .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));', 'public class Schematics implements Loadable{']


class C08SchematicsToPlansCheckHiddenTests(unittest.TestCase):
    def test_c08_schematics_to_plans_check_hidden_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematics.toPlans(Schematic, int, int,
        # boolean) (Schematics.java:287-289) is one
        # of the five bundled schematics/mod
        # methods of N2659 (batch C8-36 SLOT-B8,
        # Tier B, canonical-only). Pure transform
        # on precomputed per-tile values; the
        # multi-line return starts at rl=288.
        self.assertIn(
            'Schematics.toPlans(Schematic, int, int, boolean)',
            ledger['N2659']['java_method'],
        )
        for symbol_name in ['source_schematics_to_plans_check_hidden_state_input.tiles', 'source_schematics_to_plans_check_hidden_state_input.width', 'source_schematics_to_plans_check_hidden_state_input.height', 'source_schematics_to_plans_check_hidden_state_input.x', 'source_schematics_to_plans_check_hidden_state_input.y', 'source_schematics_to_plans_check_hidden_state_input.check_hidden', 'source_schematics_to_plans_check_hidden_state_result.plans']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2659']['source_symbols'],
                )
        self.assertIn(
            'SourceSchematicState.source_schematics_to_plans_check_hidden_state',
            ledger['N2659']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicsToPlansCheckHiddenProof',
            ledger['N2659']['runtime_proof'],
        )
        for name in ['test_c08_schematics_to_plans_check_hidden_registration', 'test_all_c08_schematics_to_plans_check_hidden_input_evidence_is_exact', 'test_schematics_to_plans_check_hidden_state', 'test_reference_graph_and_actual_c08_schematics_to_plans_check_hidden']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2659']['tests'])
        for symbol_name in ['source_schematics_to_plans_check_hidden_state_input.tiles', 'source_schematics_to_plans_check_hidden_state_input.width', 'source_schematics_to_plans_check_hidden_state_input.height', 'source_schematics_to_plans_check_hidden_state_input.x', 'source_schematics_to_plans_check_hidden_state_input.y', 'source_schematics_to_plans_check_hidden_state_input.check_hidden', 'source_schematics_to_plans_check_hidden_state_result.plans']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_to_plans_check_hidden_state'))
        self.assertTrue(ledger['N2659']['deferred_exprs'])

    def test_all_c08_schematics_to_plans_check_hidden_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_schematics_to_plans_check_hidden_state_input.tiles', 'source_schematics_to_plans_check_hidden_state_input.width', 'source_schematics_to_plans_check_hidden_state_input.height', 'source_schematics_to_plans_check_hidden_state_input.x', 'source_schematics_to_plans_check_hidden_state_input.y', 'source_schematics_to_plans_check_hidden_state_input.check_hidden', 'source_schematics_to_plans_check_hidden_state_result.plans']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_to_plans_check_hidden_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2659']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_to_plans_check_hidden_state(self):
        schematic_state = SCHEMATIC_STATE.read_text(encoding='utf-8')
        # Schematics.toPlans(Schematic, int, int,
        # boolean) (Schematics.java:287-289): map
        # tiles to BuildPlans, remove hidden (when
        # checkHidden) or locked plans, sort
        # descending by schematicPriority. After
        # the 3-arg toPlans (Java 282), before
        # getLoadouts (Java 293) in Java order.
        for line in ['static func source_schematics_to_plans_check_hidden_state(tiles: Array, width: int, height: int, x: int, y: int, check_hidden: bool) -> Dictionary:', 'return {"plans": plans}']:
            with self.subTest(line=line):
                self.assertIn(line, schematic_state)
        # Placement: toPlans < toPlansCheckHidden < getLoadouts.
        self.assertLess(
            schematic_state.index('static func source_schematics_to_plans_state('),
            schematic_state.index('static func source_schematics_to_plans_check_hidden_state('),
        )
        self.assertLess(
            schematic_state.index('static func source_schematics_to_plans_check_hidden_state('),
            schematic_state.index('static func source_schematics_get_loadouts_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_to_plans_check_hidden(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsToPlansCheckHiddenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_TO_PLANS_CHECK_HIDDEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
