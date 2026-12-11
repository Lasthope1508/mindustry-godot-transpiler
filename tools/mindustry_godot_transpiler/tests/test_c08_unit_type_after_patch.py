import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeAfterPatchProof.gd'

PROOF_KEYS = ['unit_type_after_patch_naval', 'unit_type_after_patch_legs', 'unit_type_after_patch_flying_ground_cost', 'unit_type_after_patch_hovering', 'unit_type_after_patch_ground', 'unit_type_after_patch_naval_beats_legs', 'unit_type_after_patch_requirements_nulled', 'unit_type_after_patch_stats_reset']

EXPECTED_EXPRS = ['    public void afterPatch(){', '        super.afterPatch();', '        totalRequirements = cachedRequirements = firstRequirements = null;', '        flowfieldPathType = -1;', '        pathCost = null;', '        pathCostId = -1;', '        initPathType();', '    void initPathType(){', '            naval ? Pathfinder.costNaval :', '            allowLegStep ? Pathfinder.costLegs :', '            flying ? Pathfinder.costNone :', '            hovering ? Pathfinder.costHover :', '            Pathfinder.costGround;', '            naval ? ControlPathfinder.costNaval :', '            allowLegStep ? ControlPathfinder.costLegs :', '            hovering ? ControlPathfinder.costHover :', '            ControlPathfinder.costGround;', '        pathCostId = ControlPathfinder.costTypes.indexOf(pathCost);', '        if(pathCostId == -1) pathCostId = 0;', 'public class UnitType extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_unit_type_after_patch_input.stats_intialized', 'source_unit_type_after_patch_input.naval', 'source_unit_type_after_patch_input.allow_leg_step', 'source_unit_type_after_patch_input.flying', 'source_unit_type_after_patch_input.hovering', 'source_unit_type_after_patch_result.stats_intialized', 'source_unit_type_after_patch_result.stats', 'source_unit_type_after_patch_result.total_requirements', 'source_unit_type_after_patch_result.cached_requirements', 'source_unit_type_after_patch_result.first_requirements', 'source_unit_type_after_patch_result.flowfield_path_type', 'source_unit_type_after_patch_result.path_cost', 'source_unit_type_after_patch_result.path_cost_id']


class C08UnitTypeAfterPatchTests(unittest.TestCase):
    def test_c08_unit_type_after_patch_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.afterPatch()', ledger['N2687']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2687']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_after_patch_state', ledger['N2687']['godot_owner'])
        self.assertIn('/root/C08UnitTypeAfterPatchProof', ledger['N2687']['runtime_proof'])
        for name in ['test_c08_unit_type_after_patch_registration', 'test_all_c08_unit_type_after_patch_input_evidence_is_exact', 'test_unit_type_after_patch_state', 'test_reference_graph_and_actual_c08_unit_type_after_patch']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2687']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_after_patch_state'))
        self.assertTrue(ledger['N2687']['deferred_exprs'])

    def test_all_c08_unit_type_after_patch_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_after_patch_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2687']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_after_patch_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unit_type_post_init_state('), state_text.index('static func source_unit_type_after_patch_state('))
        self.assertLess(state_text.index('static func source_unit_type_after_patch_state('), state_text.index('static func source_unit_type_before_parse_state('))
        self.assertIn('static func source_unit_type_after_patch_state(stats_intialized: bool, naval: bool, allow_leg_step: bool, flying: bool, hovering: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_after_patch(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeAfterPatchProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_AFTER_PATCH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
