import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechTreeNodeFullProof.gd'

PROOF_KEYS = ['tech_tree_node_full_sector_inserted_first', 'tech_tree_node_full_objectives_order', 'tech_tree_node_full_no_duplicate_sector', 'tech_tree_node_full_null_objectives', 'tech_tree_node_full_non_sector_context', 'tech_tree_node_full_children_run', 'tech_tree_node_full_context_restored', 'tech_tree_node_full_deterministic']

EXPECTED_EXPRS = ['    public static TechNode node(UnlockableContent content, ItemStack[] requirements, Seq<Objective> objectives, Runnable children){', '        TechNode node = new TechNode(context, content, requirements);', '        if(objectives != null){', '            node.objectives.addAll(objectives);', '        if(context != null && context.content instanceof SectorPreset preset && !node.objectives.contains(o -> o instanceof SectorComplete sc && sc.preset == preset)){', '            node.objectives.insert(0, new SectorComplete(preset));', '        TechNode prev = context;', '        context = node;', '        children.run();', '        context = prev;', '        return node;']

INPUT_SYMBOLS = ['source_tech_tree_node_full_input.content', 'source_tech_tree_node_full_input.requirements', 'source_tech_tree_node_full_input.objectives', 'source_tech_tree_node_full_input.children', 'source_tech_tree_node_full_input.ctor_objectives', 'source_tech_tree_node_full_input.context', 'source_tech_tree_node_full_result.content', 'source_tech_tree_node_full_result.requirements', 'source_tech_tree_node_full_result.objectives', 'source_tech_tree_node_full_result.children', 'source_tech_tree_node_full_result.children_run', 'source_tech_tree_node_full_result.sector_complete_inserted', 'source_tech_tree_node_full_result.context_restored']


class C08TechTreeNodeFullTests(unittest.TestCase):
    def test_c08_tech_tree_node_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable)', ledger['N2705']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2705']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_tree_node_full_state', ledger['N2705']['godot_owner'])
        self.assertIn('/root/C08TechTreeNodeFullProof', ledger['N2705']['runtime_proof'])
        for name in ['test_c08_tech_tree_node_full_registration', 'test_all_c08_tech_tree_node_full_input_evidence_is_exact', 'test_tech_tree_node_full_state', 'test_reference_graph_and_actual_c08_tech_tree_node_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2705']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_full_state'))
        self.assertTrue(ledger['N2705']['deferred_exprs'])

    def test_all_c08_tech_tree_node_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_node_full_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2705']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_tree_node_full_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_tree_node_requirements_state('), state_text.index('static func source_tech_tree_node_full_state('))
        self.assertLess(state_text.index('static func source_tech_tree_node_full_state('), state_text.index('static func source_tech_tree_node_objectives_state('))
        self.assertIn('static func source_tech_tree_node_full_state(content: Variant, requirements: Array, objectives: Variant, children: Variant, ctor_objectives: Array, context: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_tree_node_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechTreeNodeFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_TREE_NODE_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
