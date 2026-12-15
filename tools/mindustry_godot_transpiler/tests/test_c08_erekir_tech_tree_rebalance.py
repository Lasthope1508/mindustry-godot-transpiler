import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirTechTreeRebalanceProof.gd'

PROOF_KEYS = ['erekir_tech_tree_rebalance_unit_weapons', 'erekir_tech_tree_rebalance_non_erekir_skipped', 'erekir_tech_tree_rebalance_turret_requirement_gate', 'erekir_tech_tree_rebalance_item_turret_ammo', 'erekir_tech_tree_rebalance_continuous_liquid_ammo', 'erekir_tech_tree_rebalance_continuous_shoot', 'erekir_tech_tree_rebalance_balanced_once_across', 'erekir_tech_tree_rebalance_result_shape']

EXPECTED_EXPRS = ['    public static void rebalance(){', '        for(var unit : content.units().select(u -> u instanceof ErekirUnitType)){', '            if(block instanceof Turret turret && Structs.contains(block.requirements, i -> !Items.serpuloItems.contains(i.item))){', '                if(turret instanceof ItemTurret item){', '                }else if(turret instanceof ContinuousLiquidTurret cont){', '                }else if(turret instanceof ContinuousTurret cont){']

INPUT_SYMBOLS = ['source_erekir_tech_tree_rebalance_state_input.units', 'source_erekir_tech_tree_rebalance_state_input.blocks', 'source_erekir_tech_tree_rebalance_state_input.balanced', 'source_erekir_tech_tree_rebalance_state_result.ops', 'source_erekir_tech_tree_rebalance_state_result.balanced', 'source_erekir_tech_tree_rebalance_state_result.bullet_damages']


class C08ErekirTechTreeRebalanceTests(unittest.TestCase):
    def test_c08_erekir_tech_tree_rebalance_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirTechTree.rebalance()', ledger['N2802']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2802']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_erekir_tech_tree_rebalance_state', ledger['N2802']['godot_owner'])
        self.assertIn('/root/C08ErekirTechTreeRebalanceProof', ledger['N2802']['runtime_proof'])
        for name in ['test_c08_erekir_tech_tree_rebalance_registration', 'test_all_c08_erekir_tech_tree_rebalance_input_evidence_is_exact', 'test_erekir_tech_tree_rebalance_state', 'test_reference_graph_and_actual_c08_erekir_tech_tree_rebalance']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2802']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTechTreeState.source_erekir_tech_tree_rebalance_state'))
        self.assertTrue(ledger['N2802']['deferred_exprs'])

    def test_all_c08_erekir_tech_tree_rebalance_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_erekir_tech_tree_rebalance_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/ErekirTechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2802']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_tech_tree_rebalance_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_erekir_tech_tree_rebalance_state(units: Array, blocks: Array, balanced: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_loadouts_load_state('),
            state.index('static func source_erekir_tech_tree_rebalance_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_tech_tree_rebalance(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirTechTreeRebalanceProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_TECH_TREE_REBALANCE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
