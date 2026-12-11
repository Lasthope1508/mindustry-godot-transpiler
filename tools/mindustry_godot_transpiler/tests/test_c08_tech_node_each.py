import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechNodeEachProof.gd'

PROOF_KEYS = ['tech_node_each_preorder', 'tech_node_each_includes_self', 'tech_node_each_contents', 'tech_node_each_leaf', 'tech_node_each_subtree', 'tech_node_each_size', 'tech_node_each_input_untouched', 'tech_node_each_deterministic']

EXPECTED_EXPRS = ['        public void each(Cons<TechNode> consumer){', '            consumer.get(this);', '            for(var child : children){', '                child.each(consumer);']

INPUT_SYMBOLS = ['source_tech_node_each_input.nodes', 'source_tech_node_each_input.root_index', 'source_tech_node_each_result.visited', 'source_tech_node_each_result.visited_contents']


class C08TechNodeEachTests(unittest.TestCase):
    def test_c08_tech_node_each_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.TechNode.each(Cons<TechNode>)', ledger['N2705']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2705']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_node_each_state', ledger['N2705']['godot_owner'])
        self.assertIn('/root/C08TechNodeEachProof', ledger['N2705']['runtime_proof'])
        for name in ['test_c08_tech_node_each_registration', 'test_all_c08_tech_node_each_input_evidence_is_exact', 'test_tech_node_each_state', 'test_reference_graph_and_actual_c08_tech_node_each']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2705']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_each_state'))
        self.assertTrue(ledger['N2705']['deferred_exprs'])

    def test_all_c08_tech_node_each_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_each_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2705']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_node_each_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_tree_node_produce_state('), state_text.index('static func source_tech_node_each_state('))
        self.assertLess(state_text.index('static func source_tech_node_each_state('), state_text.index('static func source_tech_node_add_database_tab_state('))
        self.assertIn('static func source_tech_node_each_state(nodes: Array, root_index: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_node_each(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechNodeEachProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_NODE_EACH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
