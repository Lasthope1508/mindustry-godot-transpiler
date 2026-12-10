import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCHEMATIC_STATE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsToPlansProof.gd'

PROOF_KEYS = ['plans_centered_coordinates', 'plans_hidden_tile_removed', 'plans_core_kept_when_hidden', 'plans_locked_tile_removed', 'plans_sorted_by_priority_desc', 'plans_config_preserved', 'plans_returns_one_key_envelope', 'plans_deterministic']

EXPECTED_EXPRS = ['    public Seq<BuildPlan> toPlans(Schematic schem, int x, int y){', '        return toPlans(schem, x, y, true);', 'public class Schematics implements Loadable{']


class C08SchematicsToPlansTests(unittest.TestCase):
    def test_c08_schematics_to_plans_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematics.toPlans(Schematic, int, int)
        # (Schematics.java:282-283) is one of the
        # five bundled schematics/mod methods of
        # N2659 (batch C8-36 SLOT-B8, Tier B,
        # canonical-only). It delegates to the
        # 4-arg form with checkHidden=true.
        self.assertIn(
            'Schematics.toPlans(Schematic, int, int)',
            ledger['N2659']['java_method'],
        )
        for symbol_name in ['source_schematics_to_plans_state_input.tiles', 'source_schematics_to_plans_state_input.width', 'source_schematics_to_plans_state_input.height', 'source_schematics_to_plans_state_input.x', 'source_schematics_to_plans_state_input.y', 'source_schematics_to_plans_state_result.plans']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2659']['source_symbols'],
                )
        self.assertIn(
            'SourceSchematicState.source_schematics_to_plans_state',
            ledger['N2659']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicsToPlansProof',
            ledger['N2659']['runtime_proof'],
        )
        for name in ['test_c08_schematics_to_plans_registration', 'test_all_c08_schematics_to_plans_input_evidence_is_exact', 'test_schematics_to_plans_state', 'test_reference_graph_and_actual_c08_schematics_to_plans']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2659']['tests'])
        for symbol_name in ['source_schematics_to_plans_state_input.tiles', 'source_schematics_to_plans_state_input.width', 'source_schematics_to_plans_state_input.height', 'source_schematics_to_plans_state_input.x', 'source_schematics_to_plans_state_input.y', 'source_schematics_to_plans_state_result.plans']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_to_plans_state'))
        self.assertTrue(ledger['N2659']['deferred_exprs'])

    def test_all_c08_schematics_to_plans_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_schematics_to_plans_state_input.tiles', 'source_schematics_to_plans_state_input.width', 'source_schematics_to_plans_state_input.height', 'source_schematics_to_plans_state_input.x', 'source_schematics_to_plans_state_input.y', 'source_schematics_to_plans_state_result.plans']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_to_plans_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2659']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_to_plans_state(self):
        schematic_state = SCHEMATIC_STATE.read_text(encoding='utf-8')
        # Schematics.toPlans(Schematic, int, int)
        # (Schematics.java:282-283): delegates to
        # the 4-arg form with checkHidden=true.
        # After hasPreview (Java 196), before
        # getLoadouts (Java 293) in Java order.
        for line in ['static func source_schematics_to_plans_state(tiles: Array, width: int, height: int, x: int, y: int) -> Dictionary:', 'return source_schematics_to_plans_check_hidden_state(tiles, width, height, x, y, true)']:
            with self.subTest(line=line):
                self.assertIn(line, schematic_state)
        # Placement: hasPreview < toPlans < getLoadouts.
        self.assertLess(
            schematic_state.index('static func source_schematics_has_preview_state('),
            schematic_state.index('static func source_schematics_to_plans_state('),
        )
        self.assertLess(
            schematic_state.index('static func source_schematics_to_plans_state('),
            schematic_state.index('static func source_schematics_get_loadouts_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_to_plans(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsToPlansProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_TO_PLANS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
