import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotDeleteProof.gd'

PROOF_KEYS = ['saves_delete_backup_first', 'saves_delete_no_backup_skips', 'saves_delete_file_and_remove_ops', 'saves_delete_identity_removal', 'saves_delete_current_nulled', 'saves_delete_current_kept', 'saves_delete_unload_last', 'saves_delete_input_not_mutated']

EXPECTED_EXPRS = ['        public void delete(){', '            if(SaveIO.backupFileFor(file).exists()){', '                SaveIO.backupFileFor(file).delete();', '            file.delete();', '            saves.remove(this, true);', '            if(this == current){', '                current = null;', '            if(Core.assets.isLoaded(loadPreviewFile().path())){', '                Core.assets.unload(loadPreviewFile().path());']

INPUT_SYMBOLS = ['source_saves_save_slot_delete_state_input.slot', 'source_saves_save_slot_delete_state_input.file', 'source_saves_save_slot_delete_state_input.backup_file', 'source_saves_save_slot_delete_state_input.backup_exists', 'source_saves_save_slot_delete_state_input.saves', 'source_saves_save_slot_delete_state_input.current', 'source_saves_save_slot_delete_state_input.load_preview_path', 'source_saves_save_slot_delete_state_input.asset_loaded', 'source_saves_save_slot_delete_state_result.saves', 'source_saves_save_slot_delete_state_result.current', 'source_saves_save_slot_delete_state_result.ops']


class C08SavesSaveSlotDeleteTests(unittest.TestCase):
    def test_c08_saves_save_slot_delete_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.delete()', ledger['N2766']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2766']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_delete_state', ledger['N2766']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotDeleteProof', ledger['N2766']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_delete_registration', 'test_all_c08_saves_save_slot_delete_input_evidence_is_exact', 'test_saves_save_slot_delete_state', 'test_reference_graph_and_actual_c08_saves_save_slot_delete']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2766']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_delete_state'))
        self.assertTrue(ledger['N2766']['deferred_exprs'])

    def test_all_c08_saves_save_slot_delete_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_delete_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2766']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_delete_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_save_slot_delete_state(', state)
        self.assertLess(
            state.index("static func source_saves_save_slot_export_file_state("),
            state.index("static func source_saves_save_slot_delete_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_delete(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotDeleteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_DELETE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
