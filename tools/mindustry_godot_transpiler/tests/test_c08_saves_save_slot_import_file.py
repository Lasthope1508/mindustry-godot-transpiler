import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotImportFileProof.gd'

PROOF_KEYS = ['copy_op', 'preview_deleted', 'requested_reset', 'no_preview_keeps_requested', 'throw_wrapped', 'throw_skips_preview', 'success_no_throw', 'ops_order']
EXPECTED_EXPRS = ['        public void importFile(Fi from) throws IOException{', '                from.copyTo(file);', '                if(previewFile().exists()){', '                    requestedPreview = false;', '                    previewFile().delete();', '            }catch(Exception e){', '                throw new IOException(e);']
SYMBOLS = ['source_saves_save_slot_import_file_state_input.from_file', 'source_saves_save_slot_import_file_state_input.file', 'source_saves_save_slot_import_file_state_input.preview_file', 'source_saves_save_slot_import_file_state_input.preview_exists', 'source_saves_save_slot_import_file_state_input.requested_preview', 'source_saves_save_slot_import_file_state_input.copy_throws', 'source_saves_save_slot_import_file_state_input.error', 'source_saves_save_slot_import_file_state_result.ops', 'source_saves_save_slot_import_file_state_result.requested_preview', 'source_saves_save_slot_import_file_state_result.throws', 'source_saves_save_slot_import_file_state_result.error']


class C08SavesSaveSlotImportFileTests(unittest.TestCase):
    def test_c08_saves_save_slot_import_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.importFile(Fi)', ledger['N2743']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2743']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_import_file_state', ledger['N2743']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotImportFileProof', ledger['N2743']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_import_file_registration', 'test_all_c08_saves_save_slot_import_file_input_evidence_is_exact', 'test_saves_save_slot_import_file_state', 'test_reference_graph_and_actual_c08_saves_save_slot_import_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2743']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_import_file_state'))
        self.assertTrue(ledger['N2743']['deferred_exprs'])

    def test_all_c08_saves_save_slot_import_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_import_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2743']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_import_file_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_saves_save_slot_import_file_state(', state)
        self.assertLess(state.index('static func source_saves_save_slot_has_external_assets_state('), state.index('static func source_saves_save_slot_import_file_state('))
        self.assertLess(state.index('static func source_saves_save_slot_import_file_state('), state.index('static func source_saves_save_slot_export_file_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_import_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotImportFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_IMPORT_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
