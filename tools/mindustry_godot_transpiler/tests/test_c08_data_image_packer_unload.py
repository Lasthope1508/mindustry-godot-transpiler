import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataImagePackerUnloadProof.gd'

PROOF_KEYS = ['data_image_packer_unload_atlas_nulled', 'data_image_packer_unload_textures_removed', 'data_image_packer_unload_regions_removed', 'data_image_packer_unload_region_map_pruned', 'data_image_packer_unload_dispose_op', 'data_image_packer_unload_input_not_mutated', 'data_image_packer_unload_null_no_ops', 'data_image_packer_unload_empty_atlas_disposes']

EXPECTED_EXPRS = ['        if(patchAtlas != null){', '            for(var texture : patchAtlas.getTextures()){', '                patchAtlas.getTextures().remove(texture);', '            for(var region : patchAtlas.getRegions()){', '                patchAtlas.getRegionMap().remove(region.name);', '            patchAtlas.dispose();', '            patchAtlas = null;']

INPUT_SYMBOLS = ['source_data_image_packer_unload_state_input.patch_atlas', 'source_data_image_packer_unload_state_result.patch_atlas', 'source_data_image_packer_unload_state_result.removed_textures', 'source_data_image_packer_unload_state_result.removed_regions', 'source_data_image_packer_unload_state_result.region_map', 'source_data_image_packer_unload_state_result.ops']


class C08DataImagePackerUnloadTests(unittest.TestCase):
    def test_c08_data_image_packer_unload_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataImagePacker.unload()', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_image_packer_unload_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08DataImagePackerUnloadProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_data_image_packer_unload_registration', 'test_all_c08_data_image_packer_unload_input_evidence_is_exact', 'test_data_image_packer_unload_state', 'test_reference_graph_and_actual_c08_data_image_packer_unload']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataManagerState.source_data_image_packer_unload_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_data_image_packer_unload_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_image_packer_unload_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataImagePacker.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_image_packer_unload_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_image_packer_unload_state(patch_atlas: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_data_manager_get_content_state("),
            state.index("static func source_data_image_packer_unload_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_image_packer_unload(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataImagePackerUnloadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_IMAGE_PACKER_UNLOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
