import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesImportSaveProof.gd'

PROOF_KEYS = ['saves_import_save_next_slot_file', 'saves_import_save_name_from_source', 'saves_import_save_appends_and_current', 'saves_import_save_meta_identity', 'saves_import_save_ops_order', 'saves_import_save_settings_op', 'saves_import_save_throw_skips_rest', 'saves_import_save_input_not_mutated']

EXPECTED_EXPRS = ['    public SaveSlot importSave(Fi file) throws IOException{', '        SaveSlot slot = new SaveSlot(getNextSlotFile());', '        slot.importFile(file);', '        slot.setName(file.nameWithoutExtension());', '        saves.add(slot);', '        slot.meta = SaveIO.getMeta(slot.file);', '        current = slot;', '        return slot;']

INPUT_SYMBOLS = ['source_saves_import_save_state_input.file', 'source_saves_import_save_state_input.save_dir', 'source_saves_import_save_state_input.extension', 'source_saves_import_save_state_input.existing_files', 'source_saves_import_save_state_input.saves', 'source_saves_import_save_state_input.meta', 'source_saves_import_save_state_input.preview_file', 'source_saves_import_save_state_input.preview_exists', 'source_saves_import_save_state_input.requested_preview', 'source_saves_import_save_state_input.copy_throws', 'source_saves_import_save_state_input.error', 'source_saves_import_save_state_result.slot', 'source_saves_import_save_state_result.saves', 'source_saves_import_save_state_result.current', 'source_saves_import_save_state_result.settings_ops', 'source_saves_import_save_state_result.ops', 'source_saves_import_save_state_result.throws', 'source_saves_import_save_state_result.error']


class C08SavesImportSaveTests(unittest.TestCase):
    def test_c08_saves_import_save_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.importSave(Fi)', ledger['N2766']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2766']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_import_save_state', ledger['N2766']['godot_owner'])
        self.assertIn('/root/C08SavesImportSaveProof', ledger['N2766']['runtime_proof'])
        for name in ['test_c08_saves_import_save_registration', 'test_all_c08_saves_import_save_input_evidence_is_exact', 'test_saves_import_save_state', 'test_reference_graph_and_actual_c08_saves_import_save']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2766']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_import_save_state'))
        self.assertTrue(ledger['N2766']['deferred_exprs'])

    def test_all_c08_saves_import_save_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_import_save_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2766']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_import_save_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_import_save_state(', state)
        self.assertLess(
            state.index("static func source_saves_add_save_state("),
            state.index("static func source_saves_import_save_state("),
        )
        self.assertLess(
            state.index("static func source_saves_import_save_state("),
            state.index("static func source_saves_get_next_slot_file_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_import_save(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesImportSaveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_IMPORT_SAVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
