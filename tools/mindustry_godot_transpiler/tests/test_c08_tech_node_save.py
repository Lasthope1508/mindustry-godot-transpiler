import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechNodeSaveProof.gd'

PROOF_KEYS = ['save_puts_changed', 'save_skips_equal', 'save_key_shape', 'save_empty_no_ops', 'save_zero_amount_puts', 'save_duplicate_reads_written', 'save_order_kept', 'save_op_shape']

EXPECTED_EXPRS = ['        public void save(){', '            for(ItemStack stack : finishedRequirements){', '                String key = "req-" + content.name + "-" + stack.item.name;', '                if(Core.settings.getInt(key, 0) != stack.amount) Core.settings.put(key, stack.amount);']

INPUT_SYMBOLS = ['source_tech_node_save_input.content_name', 'source_tech_node_save_input.finished_requirements', 'source_tech_node_save_input.settings_current', 'source_tech_node_save_result.settings_ops']


class C08TechNodeSaveTests(unittest.TestCase):
    def test_c08_tech_node_save_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.TechNode.save()', ledger['N2747']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2747']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_node_save_state', ledger['N2747']['godot_owner'])
        self.assertIn('/root/C08TechNodeSaveProof', ledger['N2747']['runtime_proof'])
        for name in ['test_c08_tech_node_save_registration', 'test_all_c08_tech_node_save_input_evidence_is_exact', 'test_tech_node_save_state', 'test_reference_graph_and_actual_c08_tech_node_save']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2747']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_save_state'))
        self.assertTrue(ledger['N2747']['deferred_exprs'])

    def test_all_c08_tech_node_save_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_save_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2747']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_node_save_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_node_remove_state('), state_text.index('static func source_tech_node_save_state('))
        self.assertLess(state_text.index('static func source_tech_node_save_state('), state_text.index('static func source_erekir_tech_tree_rebalance_bullet_state('))
        self.assertIn('static func source_tech_node_save_state(content_name: String, finished_requirements: Array, settings_current: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_node_save(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechNodeSaveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_NODE_SAVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
