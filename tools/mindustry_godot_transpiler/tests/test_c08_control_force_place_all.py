import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlForcePlaceAllProof.gd'

PROOF_KEYS = ['check_place_then_configure_order', 'check_two_builds_visited_order', 'check_both_cleared', 'check_empty_still_clears', 'check_empty_no_ops', 'check_config_identity', 'check_supplier_identity', 'check_result_keys']

EXPECTED_EXPRS = ['    private void forcePlaceAll(){', '        for(var build : toBePlaced){', '            placeLandBuild(build);', '        configurePlaced();', '        toBePlaced.clear();']

INPUT_SYMBOLS = ['source_control_force_place_all_input.to_be_placed', 'source_control_force_place_all_input.to_be_placed_configs', 'source_control_force_place_all_result.ops', 'source_control_force_place_all_result.to_be_placed_cleared', 'source_control_force_place_all_result.to_be_placed_configs_cleared']


class C08ControlForcePlaceAllTests(unittest.TestCase):
    def test_c08_control_force_place_all_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.forcePlaceAll()', ledger['N2750']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2750']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_force_place_all_state', ledger['N2750']['godot_owner'])
        self.assertIn('/root/C08ControlForcePlaceAllProof', ledger['N2750']['runtime_proof'])
        for name in ['test_c08_control_force_place_all_registration', 'test_all_c08_control_force_place_all_input_evidence_is_exact', 'test_control_force_place_all_state', 'test_reference_graph_and_actual_c08_control_force_place_all']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2750']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_force_place_all_state'))
        self.assertTrue(ledger['N2750']['deferred_exprs'])

    def test_all_c08_control_force_place_all_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_force_place_all_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2750']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_force_place_all_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_game_headless_state'), state_text.index('static func source_control_force_place_all_state'))
        self.assertLess(state_text.index('static func source_control_force_place_all_state'), state_text.index('static func source_control_configure_placed_state'))
        self.assertIn('static func source_control_force_place_all_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_force_place_all(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlForcePlaceAllProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_FORCE_PLACE_ALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
