import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechTreeNodeRootProof.gd'

PROOF_KEYS = ['tech_tree_node_root_require_unlock_false', 'tech_tree_node_root_name', 'tech_tree_node_root_content', 'tech_tree_node_root_requirements', 'tech_tree_node_root_children', 'tech_tree_node_root_children_run', 'tech_tree_node_root_result_keys', 'tech_tree_node_root_deterministic']

EXPECTED_EXPRS = ['    public static TechNode nodeRoot(String name, UnlockableContent content, Runnable children){', '        return nodeRoot(name, content, false, children);']

INPUT_SYMBOLS = ['source_tech_tree_node_root_input.name', 'source_tech_tree_node_root_input.content', 'source_tech_tree_node_root_input.children', 'source_tech_tree_node_root_input.research_requirements', 'source_tech_tree_node_root_result.name', 'source_tech_tree_node_root_result.content', 'source_tech_tree_node_root_result.require_unlock', 'source_tech_tree_node_root_result.requirements', 'source_tech_tree_node_root_result.children', 'source_tech_tree_node_root_result.children_run']


class C08TechTreeNodeRootTests(unittest.TestCase):
    def test_c08_tech_tree_node_root_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.nodeRoot(String, UnlockableContent, Runnable)', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_tree_node_root_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08TechTreeNodeRootProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_tech_tree_node_root_registration', 'test_all_c08_tech_tree_node_root_input_evidence_is_exact', 'test_tech_tree_node_root_state', 'test_reference_graph_and_actual_c08_tech_tree_node_root']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_root_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_tech_tree_node_root_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_root_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_tree_node_root_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_node_localized_name_state('), state_text.index('static func source_tech_tree_node_root_state('))
        self.assertLess(state_text.index('static func source_tech_tree_node_root_state('), state_text.index('static func source_tech_tree_node_children_state('))
        self.assertIn('static func source_tech_tree_node_root_state(name: String, content: Variant, children: Variant, research_requirements: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_tree_node_root(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechTreeNodeRootProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_TREE_NODE_ROOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
