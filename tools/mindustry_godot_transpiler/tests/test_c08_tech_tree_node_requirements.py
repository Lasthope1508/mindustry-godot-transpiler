import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechTreeNodeRequirementsProof.gd'

PROOF_KEYS = ['tech_tree_node_requirements_content', 'tech_tree_node_requirements_verbatim', 'tech_tree_node_requirements_objectives_null', 'tech_tree_node_requirements_children', 'tech_tree_node_requirements_children_run', 'tech_tree_node_requirements_empty', 'tech_tree_node_requirements_result_keys', 'tech_tree_node_requirements_deterministic']

EXPECTED_EXPRS = ['    public static TechNode node(UnlockableContent content, ItemStack[] requirements, Runnable children){', '        return node(content, requirements, null, children);']

INPUT_SYMBOLS = ['source_tech_tree_node_requirements_input.content', 'source_tech_tree_node_requirements_input.requirements', 'source_tech_tree_node_requirements_input.children', 'source_tech_tree_node_requirements_result.content', 'source_tech_tree_node_requirements_result.requirements', 'source_tech_tree_node_requirements_result.objectives', 'source_tech_tree_node_requirements_result.children', 'source_tech_tree_node_requirements_result.children_run']


class C08TechTreeNodeRequirementsTests(unittest.TestCase):
    def test_c08_tech_tree_node_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.node(UnlockableContent, ItemStack[], Runnable)', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_tree_node_requirements_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08TechTreeNodeRequirementsProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_tech_tree_node_requirements_registration', 'test_all_c08_tech_tree_node_requirements_input_evidence_is_exact', 'test_tech_tree_node_requirements_state', 'test_reference_graph_and_actual_c08_tech_tree_node_requirements']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_requirements_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_tech_tree_node_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_tree_node_requirements_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_tree_node_children_state('), state_text.index('static func source_tech_tree_node_requirements_state('))
        self.assertLess(state_text.index('static func source_tech_tree_node_requirements_state('), state_text.index('static func source_tech_tree_node_objectives_state('))
        self.assertIn('static func source_tech_tree_node_requirements_state(content: Variant, requirements: Array, children: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_tree_node_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechTreeNodeRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_TREE_NODE_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
