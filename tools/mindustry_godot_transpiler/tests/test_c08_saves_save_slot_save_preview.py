import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotSavePreviewProof.gd'

PROOF_KEYS = ['saves_save_preview_unloads_when_loaded', 'saves_save_preview_no_unload_when_absent', 'saves_save_preview_submit_after_unload', 'saves_save_preview_clears_flag', 'saves_save_preview_throw_keeps_flag', 'saves_save_preview_throw_logs', 'saves_save_preview_flag_already_false', 'saves_save_preview_two_keys']

EXPECTED_EXPRS = ['        private void savePreview(){', '            if(Core.assets.isLoaded(loadPreviewFile().path())){', '                Core.assets.unload(loadPreviewFile().path());', '            mainExecutor.submit(() -> {', '                    previewFile().writePng(renderer.minimap.getPixmap());', '                    requestedPreview = false;', '                }catch(Throwable t){', '                    Log.err(t);']

INPUT_SYMBOLS = ['source_saves_save_slot_save_preview_state_input.load_preview_path', 'source_saves_save_slot_save_preview_state_input.asset_loaded', 'source_saves_save_slot_save_preview_state_input.preview_file', 'source_saves_save_slot_save_preview_state_input.requested_preview', 'source_saves_save_slot_save_preview_state_input.write_throws', 'source_saves_save_slot_save_preview_state_input.error', 'source_saves_save_slot_save_preview_state_result.ops', 'source_saves_save_slot_save_preview_state_result.requested_preview']


class C08SavesSaveSlotSavePreviewTests(unittest.TestCase):
    def test_c08_saves_save_slot_save_preview_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.savePreview()', ledger['N2766']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2766']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_save_preview_state', ledger['N2766']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotSavePreviewProof', ledger['N2766']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_save_preview_registration', 'test_all_c08_saves_save_slot_save_preview_input_evidence_is_exact', 'test_saves_save_slot_save_preview_state', 'test_reference_graph_and_actual_c08_saves_save_slot_save_preview']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2766']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_save_preview_state'))
        self.assertTrue(ledger['N2766']['deferred_exprs'])

    def test_all_c08_saves_save_slot_save_preview_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_save_preview_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2766']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_save_preview_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_save_slot_save_preview_state(', state)
        self.assertLess(
            state.index("static func source_saves_save_slot_save_state("),
            state.index("static func source_saves_save_slot_save_preview_state("),
        )
        self.assertLess(
            state.index("static func source_saves_save_slot_save_preview_state("),
            state.index("static func source_saves_save_slot_index_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_save_preview(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotSavePreviewProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_SAVE_PREVIEW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
