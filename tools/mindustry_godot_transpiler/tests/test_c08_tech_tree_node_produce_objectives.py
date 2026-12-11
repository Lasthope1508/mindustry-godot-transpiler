import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechTreeNodeProduceObjectivesProof.gd'

PROOF_KEYS = ['tech_tree_node_produce_objectives_appended', 'tech_tree_node_produce_objectives_first_kept', 'tech_tree_node_produce_objectives_requirements', 'tech_tree_node_produce_objectives_input_not_mutated', 'tech_tree_node_produce_objectives_children_run', 'tech_tree_node_produce_objectives_empty_start', 'tech_tree_node_produce_objectives_result_keys', 'tech_tree_node_produce_objectives_deterministic']

EXPECTED_EXPRS = ['    public static TechNode nodeProduce(UnlockableContent content, Seq<Objective> objectives, Runnable children){', '        return node(content, content.researchRequirements(), objectives.add(new Produce(content)), children);']

INPUT_SYMBOLS = ['source_tech_tree_node_produce_objectives_input.content', 'source_tech_tree_node_produce_objectives_input.objectives', 'source_tech_tree_node_produce_objectives_input.children', 'source_tech_tree_node_produce_objectives_input.research_requirements', 'source_tech_tree_node_produce_objectives_result.content', 'source_tech_tree_node_produce_objectives_result.requirements', 'source_tech_tree_node_produce_objectives_result.objectives', 'source_tech_tree_node_produce_objectives_result.children', 'source_tech_tree_node_produce_objectives_result.children_run']


class C08TechTreeNodeProduceObjectivesTests(unittest.TestCase):
    def test_c08_tech_tree_node_produce_objectives_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.nodeProduce(UnlockableContent, Seq<Objective>, Runnable)', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_tree_node_produce_objectives_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08TechTreeNodeProduceObjectivesProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_tech_tree_node_produce_objectives_registration', 'test_all_c08_tech_tree_node_produce_objectives_input_evidence_is_exact', 'test_tech_tree_node_produce_objectives_state', 'test_reference_graph_and_actual_c08_tech_tree_node_produce_objectives']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_produce_objectives_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_tech_tree_node_produce_objectives_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_produce_objectives_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_tree_node_produce_objectives_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_tree_node_state('), state_text.index('static func source_tech_tree_node_produce_objectives_state('))
        self.assertLess(state_text.index('static func source_tech_tree_node_produce_objectives_state('), state_text.index('static func source_tech_tree_node_produce_state('))
        self.assertIn('static func source_tech_tree_node_produce_objectives_state(content: Variant, objectives: Array, children: Variant, research_requirements: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_tree_node_produce_objectives(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechTreeNodeProduceObjectivesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_TREE_NODE_PRODUCE_OBJECTIVES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
