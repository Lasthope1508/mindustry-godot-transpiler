import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechTreeNodeRootRequireUnlockProof.gd'

PROOF_KEYS = ['tech_tree_node_root_require_unlock_true', 'tech_tree_node_root_require_unlock_name', 'tech_tree_node_root_require_unlock_content', 'tech_tree_node_root_require_unlock_requirements', 'tech_tree_node_root_require_unlock_children_run', 'tech_tree_node_root_require_unlock_roots_appended', 'tech_tree_node_root_require_unlock_roots_input_untouched', 'tech_tree_node_root_require_unlock_deterministic']

EXPECTED_EXPRS = ['    public static TechNode nodeRoot(String name, UnlockableContent content, boolean requireUnlock, Runnable children){', '        var root = node(content, content.researchRequirements(), children);', '        root.name = name;', '        root.requiresUnlock = requireUnlock;', '        roots.add(root);', '        return root;']

INPUT_SYMBOLS = ['source_tech_tree_node_root_require_unlock_input.name', 'source_tech_tree_node_root_require_unlock_input.content', 'source_tech_tree_node_root_require_unlock_input.require_unlock', 'source_tech_tree_node_root_require_unlock_input.children', 'source_tech_tree_node_root_require_unlock_input.research_requirements', 'source_tech_tree_node_root_require_unlock_input.roots', 'source_tech_tree_node_root_require_unlock_result.name', 'source_tech_tree_node_root_require_unlock_result.content', 'source_tech_tree_node_root_require_unlock_result.require_unlock', 'source_tech_tree_node_root_require_unlock_result.requirements', 'source_tech_tree_node_root_require_unlock_result.children', 'source_tech_tree_node_root_require_unlock_result.children_run', 'source_tech_tree_node_root_require_unlock_result.roots']


class C08TechTreeNodeRootRequireUnlockTests(unittest.TestCase):
    def test_c08_tech_tree_node_root_require_unlock_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable)', ledger['N2705']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2705']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_tree_node_root_require_unlock_state', ledger['N2705']['godot_owner'])
        self.assertIn('/root/C08TechTreeNodeRootRequireUnlockProof', ledger['N2705']['runtime_proof'])
        for name in ['test_c08_tech_tree_node_root_require_unlock_registration', 'test_all_c08_tech_tree_node_root_require_unlock_input_evidence_is_exact', 'test_tech_tree_node_root_require_unlock_state', 'test_reference_graph_and_actual_c08_tech_tree_node_root_require_unlock']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2705']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_root_require_unlock_state'))
        self.assertTrue(ledger['N2705']['deferred_exprs'])

    def test_all_c08_tech_tree_node_root_require_unlock_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_root_require_unlock_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2705']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_tree_node_root_require_unlock_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_tree_node_root_state('), state_text.index('static func source_tech_tree_node_root_require_unlock_state('))
        self.assertLess(state_text.index('static func source_tech_tree_node_root_require_unlock_state('), state_text.index('static func source_tech_tree_node_children_state('))
        self.assertIn('static func source_tech_tree_node_root_require_unlock_state(name: String, content: Variant, require_unlock: bool, children: Variant, research_requirements: Array, roots: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_tree_node_root_require_unlock(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechTreeNodeRootRequireUnlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_TREE_NODE_ROOT_REQUIRE_UNLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
