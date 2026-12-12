import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirTechTreeRebalanceBulletProof.gd'

PROOF_KEYS = ['erekir_tech_tree_rebalance_bullet_first_scales', 'erekir_tech_tree_rebalance_bullet_added_true', 'erekir_tech_tree_rebalance_bullet_second_untouched', 'erekir_tech_tree_rebalance_bullet_set_grows', 'erekir_tech_tree_rebalance_bullet_float32', 'erekir_tech_tree_rebalance_bullet_zero_damage', 'erekir_tech_tree_rebalance_bullet_input_untouched', 'erekir_tech_tree_rebalance_bullet_negative_damage']

EXPECTED_EXPRS = ['    static void rebalanceBullet(BulletType bullet){', '        if(balanced.add(bullet.id)){', '            bullet.damage *= 0.75f;']

INPUT_SYMBOLS = ['source_erekir_tech_tree_rebalance_bullet_input.balanced', 'source_erekir_tech_tree_rebalance_bullet_input.bullet_id', 'source_erekir_tech_tree_rebalance_bullet_input.damage', 'source_erekir_tech_tree_rebalance_bullet_result.balanced', 'source_erekir_tech_tree_rebalance_bullet_result.damage', 'source_erekir_tech_tree_rebalance_bullet_result.added']


class C08ErekirTechTreeRebalanceBulletTests(unittest.TestCase):
    def test_c08_erekir_tech_tree_rebalance_bullet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirTechTree.rebalanceBullet(BulletType)', ledger['N2724']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2724']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_erekir_tech_tree_rebalance_bullet_state', ledger['N2724']['godot_owner'])
        self.assertIn('/root/C08ErekirTechTreeRebalanceBulletProof', ledger['N2724']['runtime_proof'])
        for name in ['test_c08_erekir_tech_tree_rebalance_bullet_registration', 'test_all_c08_erekir_tech_tree_rebalance_bullet_input_evidence_is_exact', 'test_erekir_tech_tree_rebalance_bullet_state', 'test_reference_graph_and_actual_c08_erekir_tech_tree_rebalance_bullet']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2724']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_erekir_tech_tree_rebalance_bullet_state'))
        self.assertTrue(ledger['N2724']['deferred_exprs'])

    def test_all_c08_erekir_tech_tree_rebalance_bullet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_erekir_tech_tree_rebalance_bullet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/ErekirTechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2724']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_tech_tree_rebalance_bullet_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_node_remove_state('), state_text.index('static func source_erekir_tech_tree_rebalance_bullet_state('))
        self.assertIn('static func source_erekir_tech_tree_rebalance_bullet_state(balanced: Array, bullet_id: int, damage: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_tech_tree_rebalance_bullet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirTechTreeRebalanceBulletProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_TECH_TREE_REBALANCE_BULLET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
