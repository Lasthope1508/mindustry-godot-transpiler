import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherApplyProof.gd'

PROOF_KEYS = ['apply_ops_delegate', 'apply_reload_true', 'apply_patches_identity', 'apply_content_identity', 'apply_arg_order', 'apply_single_op', 'apply_empty_seqs', 'apply_no_unapply_op']

EXPECTED_EXPRS = ['public class DataPatcher{', '    public void apply(Seq<PatchAsset> patches, Seq<ContentAsset> content){', '        apply(patches, content, true);', '    }']

INPUT_SYMBOLS = ['source_data_patcher_apply_state_input.patches', 'source_data_patcher_apply_state_input.content', 'source_data_patcher_apply_state_result.ops', 'source_data_patcher_apply_state_result.reload_content_world']


class C08DataPatcherApplyTests(unittest.TestCase):
    def test_c08_data_patcher_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.apply(Seq<PatchAsset>, Seq<ContentAsset>)', ledger['N2789']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2789']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_apply_state', ledger['N2789']['godot_owner'])
        self.assertIn('/root/C08DataPatcherApplyProof', ledger['N2789']['runtime_proof'])
        for name in ['test_c08_data_patcher_apply_registration', 'test_all_c08_data_patcher_apply_input_evidence_is_exact', 'test_data_patcher_apply_state', 'test_reference_graph_and_actual_c08_data_patcher_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2789']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_apply_state'))
        self.assertTrue(ledger['N2789']['deferred_exprs'])

    def test_all_c08_data_patcher_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2789']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_is_patched_state('), state_text.index('static func source_data_patcher_apply_state('))
        self.assertLess(state_text.index('static func source_data_patcher_apply_state('), state_text.index('static func source_data_patcher_unapply_state('))
        self.assertIn('static func source_data_patcher_apply_state(patches: Array, content: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
