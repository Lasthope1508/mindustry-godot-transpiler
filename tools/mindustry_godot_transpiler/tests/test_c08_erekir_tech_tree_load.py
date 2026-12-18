import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirTechTreeLoadProof.gd'

PROOF_KEYS = ['full_count_order', 'root_and_children', 'objectives_pinned', 'parents_pinned', 'cost_multipliers', 'produce_tail', 'throw_first_leg', 'throw_last_leg']

EXPECTED_EXPRS = ['    public static void load(){', '        rebalance();', '        Seq<Objective> erekirSector = Seq.with(new OnPlanet(Planets.erekir));', '        for(var item : content.items()) costMultipliers.put(item, 0.9f);', '        costMultipliers.put(Items.oxide, 0.5f);', '        costMultipliers.put(Items.phaseFabric, 0.2f);', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', '            context().researchCostMultipliers = costMultipliers;', '            node(duct, erekirSector, () -> {', '            node(onset, () -> {', '            nodeProduce(Items.beryllium, () -> {']

INPUT_SYMBOLS = ['source_erekir_tech_tree_load_state_input.throw_at', 'source_erekir_tech_tree_load_state_input.error', 'source_erekir_tech_tree_load_state_result.assignments', 'source_erekir_tech_tree_load_state_result.kinds', 'source_erekir_tech_tree_load_state_result.parents', 'source_erekir_tech_tree_load_state_result.objectives', 'source_erekir_tech_tree_load_state_result.root_name', 'source_erekir_tech_tree_load_state_result.root_content', 'source_erekir_tech_tree_load_state_result.root_flag', 'source_erekir_tech_tree_load_state_result.rebalance_called', 'source_erekir_tech_tree_load_state_result.cost_default', 'source_erekir_tech_tree_load_state_result.cost_overrides', 'source_erekir_tech_tree_load_state_result.context_cost_assigned', 'source_erekir_tech_tree_load_state_result.tech_tree_assigned', 'source_erekir_tech_tree_load_state_result.throws', 'source_erekir_tech_tree_load_state_result.completed']


class C08ErekirTechTreeLoadTests(unittest.TestCase):
    def test_c08_erekir_tech_tree_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirTechTree.load()', ledger['N2845']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2845']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_erekir_tech_tree_load_state', ledger['N2845']['godot_owner'])
        self.assertIn('/root/C08ErekirTechTreeLoadProof', ledger['N2845']['runtime_proof'])
        for name in ['test_c08_erekir_tech_tree_load_registration', 'test_all_c08_erekir_tech_tree_load_input_evidence_is_exact', 'test_erekir_tech_tree_load_state', 'test_reference_graph_and_actual_c08_erekir_tech_tree_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2845']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTechTreeState.source_erekir_tech_tree_load_state'))
        self.assertTrue(ledger['N2845']['deferred_exprs'])

    def test_all_c08_erekir_tech_tree_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_erekir_tech_tree_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/ErekirTechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2845']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_tech_tree_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_erekir_tech_tree_load_state(', state)
        self.assertLess(state.index('static func source_erekir_tech_tree_rebalance_state('), state.index('static func source_erekir_tech_tree_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_tech_tree_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirTechTreeLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_TECH_TREE_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
