import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlSetInputProof.gd'

PROOF_KEYS = ['check_remove_then_add', 'check_no_add_when_absent', 'check_block_carry_over', 'check_null_block_carries', 'check_input_is_new', 'check_old_identity_in_remove', 'check_new_identity_in_add', 'check_result_keys']

EXPECTED_EXPRS = ['    public void setInput(InputHandler newInput){', '        Block block = input.block;', '        boolean added = Core.input.getInputProcessors().contains(input);', '        input.remove();', '        this.input = newInput;', '        newInput.block = block;', '        if(added){', '            newInput.add();']

INPUT_SYMBOLS = ['source_control_set_input_input.old_input', 'source_control_set_input_input.new_input', 'source_control_set_input_input.block', 'source_control_set_input_input.processor_present', 'source_control_set_input_result.input', 'source_control_set_input_result.block', 'source_control_set_input_result.ops']


class C08ControlSetInputTests(unittest.TestCase):
    def test_c08_control_set_input_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.setInput(InputHandler)', ledger['N2750']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2750']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_set_input_state', ledger['N2750']['godot_owner'])
        self.assertIn('/root/C08ControlSetInputProof', ledger['N2750']['runtime_proof'])
        for name in ['test_c08_control_set_input_registration', 'test_all_c08_control_set_input_input_evidence_is_exact', 'test_control_set_input_state', 'test_reference_graph_and_actual_c08_control_set_input']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2750']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_set_input_state'))
        self.assertTrue(ledger['N2750']['deferred_exprs'])

    def test_all_c08_control_set_input_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_set_input_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2750']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_set_input_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_check_auto_unlocks_state'), state_text.index('static func source_control_set_input_state'))
        self.assertLess(state_text.index('static func source_control_set_input_state'), state_text.index('static func source_control_play_map_state'))
        self.assertIn('static func source_control_set_input_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_set_input(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlSetInputProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_SET_INPUT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
