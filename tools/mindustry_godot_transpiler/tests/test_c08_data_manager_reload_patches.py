import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerReloadPatchesProof.gd'

PROOF_KEYS = ['reload_patches_same_skips_set', 'reload_patches_diff_sets', 'reload_patches_set_copies_contents', 'reload_patches_apply_param_identity', 'reload_patches_unapply_before_apply', 'reload_patches_rebuild_last', 'reload_patches_ordered_assets', 'reload_patches_empty_diff_sets']

EXPECTED_EXPRS = ['public class DataManager{', '    public void reloadPatches(Seq<PatchAsset> patches){', '        if(patches != getPatches()) getPatches().set(patches);', '', '        patcher.unapply();', '        patcher.apply(patches, getContent());', '', '        rebuildOrderedAssets();', '    }']

INPUT_SYMBOLS = ['source_data_manager_reload_patches_state_input.patches', 'source_data_manager_reload_patches_state_input.current_patches', 'source_data_manager_reload_patches_state_input.content', 'source_data_manager_reload_patches_state_input.types', 'source_data_manager_reload_patches_state_result.ops', 'source_data_manager_reload_patches_state_result.set_applied', 'source_data_manager_reload_patches_state_result.current_patches', 'source_data_manager_reload_patches_state_result.ordered_assets', 'source_data_manager_reload_patches_state_result.ordered_external_assets']


class C08DataManagerReloadPatchesTests(unittest.TestCase):
    def test_c08_data_manager_reload_patches_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataManager.reloadPatches(Seq<PatchAsset>)', ledger['N2758']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2758']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_manager_reload_patches_state', ledger['N2758']['godot_owner'])
        self.assertIn('/root/C08DataManagerReloadPatchesProof', ledger['N2758']['runtime_proof'])
        for name in ['test_c08_data_manager_reload_patches_registration', 'test_all_c08_data_manager_reload_patches_input_evidence_is_exact', 'test_data_manager_reload_patches_state', 'test_reference_graph_and_actual_c08_data_manager_reload_patches']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2758']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_reload_patches_state'))
        self.assertTrue(ledger['N2758']['deferred_exprs'])

    def test_all_c08_data_manager_reload_patches_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_reload_patches_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2758']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_reload_patches_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_manager_reload_content_state('), state_text.index('static func source_data_manager_reload_patches_state('))
        self.assertLess(state_text.index('static func source_data_manager_reload_patches_state('), state_text.index('static func source_data_manager_reload_images_state('))
        self.assertIn('static func source_data_manager_reload_patches_state(patches: Array, current_patches: Array, content: Array, types: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_reload_patches(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerReloadPatchesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_RELOAD_PATCHES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
