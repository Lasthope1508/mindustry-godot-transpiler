import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotPreviewTextureProof.gd'

PROOF_KEYS = ['saves_save_slot_preview_texture_ops', 'saves_save_slot_preview_texture_missing', 'saves_save_slot_preview_texture_loaded', 'saves_save_slot_preview_texture_request', 'saves_save_slot_preview_texture_already', 'saves_save_slot_preview_texture_keys', 'saves_save_slot_preview_texture_repeatable', 'saves_save_slot_preview_texture_not_empty']

EXPECTED_EXPRS = ['        public Texture previewTexture(){', '            if(!previewFile().exists()){', '            }else if(Core.assets.isLoaded(loadPreviewFile().path())){', '                return Core.assets.get(loadPreviewFile().path());', '            }else if(!requestedPreview){', '                Core.assets.load(new AssetDescriptor<>(loadPreviewFile(), Texture.class));', '                requestedPreview = true;']

INPUT_SYMBOLS = ['source_saves_save_slot_preview_texture_state_input.preview_exists', 'source_saves_save_slot_preview_texture_state_input.asset_loaded', 'source_saves_save_slot_preview_texture_state_input.requested_preview', 'source_saves_save_slot_preview_texture_state_input.load_preview_path', 'source_saves_save_slot_preview_texture_state_input.texture', 'source_saves_save_slot_preview_texture_state_result.ops', 'source_saves_save_slot_preview_texture_state_result.texture', 'source_saves_save_slot_preview_texture_state_result.requested_preview']


class C08SavesSaveSlotPreviewTextureTests(unittest.TestCase):
    def test_c08_saves_save_slot_preview_texture_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.previewTexture()', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_preview_texture_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotPreviewTextureProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_preview_texture_registration', 'test_all_c08_saves_save_slot_preview_texture_input_evidence_is_exact', 'test_saves_save_slot_preview_texture_state', 'test_reference_graph_and_actual_c08_saves_save_slot_preview_texture']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_preview_texture_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_saves_save_slot_preview_texture_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_preview_texture_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_preview_texture_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_save_slot_preview_texture_state(preview_exists: bool, asset_loaded: bool, requested_preview: bool, load_preview_path: String, texture: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_saves_save_slot_load_context_state("),
            state.index("static func source_saves_save_slot_preview_texture_state("),
        )
        self.assertLess(
            state.index("static func source_saves_save_slot_preview_texture_state("),
            state.index("static func source_saves_save_slot_save_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_preview_texture(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotPreviewTextureProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_PREVIEW_TEXTURE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
