import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherAfterProof.gd'

PROOF_KEYS = ['data_patcher_after_appends_callback', 'data_patcher_after_preserves_order', 'data_patcher_after_duplicate_token_kept', 'data_patcher_after_does_not_invoke', 'data_patcher_after_other_lists_untouched', 'data_patcher_after_input_state_untouched', 'data_patcher_after_empty_start', 'data_patcher_after_after_patch_descriptor_kept']

EXPECTED_EXPRS = ['    void after(Runnable run){', '        afterCallbacks.add(run);']

INPUT_SYMBOLS = ['source_data_patcher_after_input.state', 'source_data_patcher_after_input.callback', 'source_data_patcher_after_result.state']


class C08DataPatcherAfterTests(unittest.TestCase):
    def test_c08_data_patcher_after_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.after(Runnable)', ledger['N2709']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2709']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_after_state', ledger['N2709']['godot_owner'])
        self.assertIn('/root/C08DataPatcherAfterProof', ledger['N2709']['runtime_proof'])
        for name in ['test_c08_data_patcher_after_registration', 'test_all_c08_data_patcher_after_input_evidence_is_exact', 'test_data_patcher_after_state', 'test_reference_graph_and_actual_c08_data_patcher_after']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2709']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_after_state'))
        self.assertTrue(ledger['N2709']['deferred_exprs'])

    def test_all_c08_data_patcher_after_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_after_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2709']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_after_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_warn_context_state('), state_text.index('static func source_data_patcher_after_state('))
        self.assertLess(state_text.index('static func source_data_patcher_after_state('), state_text.index('static func source_data_patcher_copy_array_state('))
        self.assertIn('static func source_data_patcher_after_state(state: Dictionary, callback: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_after(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherAfterProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_AFTER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
