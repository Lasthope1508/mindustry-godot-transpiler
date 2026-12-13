import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerReloadContentProof.gd'

PROOF_KEYS = ['reload_content_unapply_first', 'reload_content_apply_args_identity', 'reload_content_flag_false_passthrough', 'reload_content_rebuild_last', 'reload_content_ordered_assets', 'reload_content_external_assets', 'reload_content_ops_count', 'reload_content_empty_lists']

EXPECTED_EXPRS = ['public class DataManager{', '    public void reloadContent(boolean reloadArrays){', '', '        patcher.unapply(reloadArrays);', '        patcher.apply(getPatches(), getContent(), reloadArrays);', '', '        rebuildOrderedAssets();', '    }']

INPUT_SYMBOLS = ['source_data_manager_reload_content_state_input.reload_arrays', 'source_data_manager_reload_content_state_input.patches', 'source_data_manager_reload_content_state_input.content', 'source_data_manager_reload_content_state_input.types', 'source_data_manager_reload_content_state_result.ops', 'source_data_manager_reload_content_state_result.ordered_assets', 'source_data_manager_reload_content_state_result.ordered_external_assets']


class C08DataManagerReloadContentTests(unittest.TestCase):
    def test_c08_data_manager_reload_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataManager.reloadContent(boolean)', ledger['N2758']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2758']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_manager_reload_content_state', ledger['N2758']['godot_owner'])
        self.assertIn('/root/C08DataManagerReloadContentProof', ledger['N2758']['runtime_proof'])
        for name in ['test_c08_data_manager_reload_content_registration', 'test_all_c08_data_manager_reload_content_input_evidence_is_exact', 'test_data_manager_reload_content_state', 'test_reference_graph_and_actual_c08_data_manager_reload_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2758']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_reload_content_state'))
        self.assertTrue(ledger['N2758']['deferred_exprs'])

    def test_all_c08_data_manager_reload_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_reload_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2758']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_reload_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_manager_reload_content_state('), state_text.index('static func source_data_manager_reload_patches_state('))
        self.assertIn('static func source_data_manager_reload_content_state(reload_arrays: bool, patches: Array, content: Array, types: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_reload_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerReloadContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_RELOAD_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
