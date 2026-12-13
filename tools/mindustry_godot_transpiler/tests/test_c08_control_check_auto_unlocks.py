import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlCheckAutoUnlocksProof.gd'

PROOF_KEYS = ['check_net_client_early_return', 'check_root_no_req_unlocks', 'check_parent_locked_blocks', 'check_parent_unlocked_unlocks', 'check_requirements_block', 'check_incomplete_objective_blocks', 'check_already_unlocked_skipped', 'check_objectives_short_circuit']

EXPECTED_EXPRS = ['    public void checkAutoUnlocks(){', '        if(net.client()) return;', '        for(TechNode node : TechTree.all){', '            if(!node.content.unlocked() && (node.parent == null || node.parent.content.unlocked()) && node.requirements.length == 0 && !node.objectives.contains(o -> !o.complete())){', '                node.content.unlock();']

INPUT_SYMBOLS = ['source_control_check_auto_unlocks_input.net_client', 'source_control_check_auto_unlocks_input.nodes', 'source_control_check_auto_unlocks_result.unlocked_names', 'source_control_check_auto_unlocks_result.unlock_results', 'source_control_check_auto_unlocks_result.objectives_evaluated', 'source_control_check_auto_unlocks_result.visited']


class C08ControlCheckAutoUnlocksTests(unittest.TestCase):
    def test_c08_control_check_auto_unlocks_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.checkAutoUnlocks()', ledger['N2750']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2750']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_check_auto_unlocks_state', ledger['N2750']['godot_owner'])
        self.assertIn('/root/C08ControlCheckAutoUnlocksProof', ledger['N2750']['runtime_proof'])
        for name in ['test_c08_control_check_auto_unlocks_registration', 'test_all_c08_control_check_auto_unlocks_input_evidence_is_exact', 'test_control_check_auto_unlocks_state', 'test_reference_graph_and_actual_c08_control_check_auto_unlocks']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2750']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_check_auto_unlocks_state'))
        self.assertTrue(ledger['N2750']['deferred_exprs'])

    def test_all_c08_control_check_auto_unlocks_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_check_auto_unlocks_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2750']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_check_auto_unlocks_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_place_land_build_state'), state_text.index('static func source_control_check_auto_unlocks_state'))
        self.assertLess(state_text.index('static func source_control_check_auto_unlocks_state'), state_text.index('static func source_control_set_input_state'))
        self.assertIn('static func source_control_check_auto_unlocks_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_check_auto_unlocks(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlCheckAutoUnlocksProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_CHECK_AUTO_UNLOCKS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
