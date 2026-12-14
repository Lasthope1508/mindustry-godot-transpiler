import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherUnapplyProof.gd'

PROOF_KEYS = ['data_patcher_unapply_delegate_op', 'data_patcher_unapply_reload_true', 'data_patcher_unapply_single_op', 'data_patcher_unapply_fresh_ops', 'data_patcher_unapply_repeat_same', 'data_patcher_unapply_no_extra_ops', 'data_patcher_unapply_op_is_array', 'data_patcher_unapply_op_size_two']

EXPECTED_EXPRS = ['    public void unapply(){', '        unapply(true);']

INPUT_SYMBOLS = ['source_data_patcher_unapply_state_result.ops']


class C08DataPatcherUnapplyTests(unittest.TestCase):
    def test_c08_data_patcher_unapply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.unapply()', ledger['N2768']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2768']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_unapply_state', ledger['N2768']['godot_owner'])
        self.assertIn('/root/C08DataPatcherUnapplyProof', ledger['N2768']['runtime_proof'])
        for name in ['test_c08_data_patcher_unapply_registration', 'test_all_c08_data_patcher_unapply_input_evidence_is_exact', 'test_data_patcher_unapply_state', 'test_reference_graph_and_actual_c08_data_patcher_unapply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2768']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_unapply_state'))
        self.assertTrue(ledger['N2768']['deferred_exprs'])

    def test_all_c08_data_patcher_unapply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_unapply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2768']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_unapply_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_patcher_unapply_state(', state)
        self.assertLess(state.index("static func source_data_patcher_is_patched_state("), state.index("static func source_data_patcher_unapply_state("))
        self.assertLess(state.index("static func source_data_patcher_unapply_state("), state.index("static func source_data_patcher_get_added_content_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_unapply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherUnapplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_UNAPPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
