import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotSetAutosaveProof.gd'

PROOF_KEYS = ['saves_save_slot_set_autosave_key', 'saves_save_slot_set_autosave_true', 'saves_save_slot_set_autosave_false', 'saves_save_slot_set_autosave_dotted', 'saves_save_slot_set_autosave_op_shape', 'saves_save_slot_set_autosave_index_sibling', 'saves_save_slot_set_autosave_suffix', 'saves_save_slot_set_autosave_single_op']

EXPECTED_EXPRS = ['        public void setAutosave(boolean save){', '            Core.settings.put("save-" + index() + "-autosave", save);']

INPUT_SYMBOLS = ['source_saves_save_slot_set_autosave_input.file_path', 'source_saves_save_slot_set_autosave_input.save', 'source_saves_save_slot_set_autosave_result.settings_ops']


class C08SavesSaveSlotSetAutosaveTests(unittest.TestCase):
    def test_c08_saves_save_slot_set_autosave_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.setAutosave(boolean)', ledger['N2736']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2736']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_set_autosave_state', ledger['N2736']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotSetAutosaveProof', ledger['N2736']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_set_autosave_registration', 'test_all_c08_saves_save_slot_set_autosave_input_evidence_is_exact', 'test_saves_save_slot_set_autosave_state', 'test_reference_graph_and_actual_c08_saves_save_slot_set_autosave']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2736']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_set_autosave_state'))
        self.assertTrue(ledger['N2736']['deferred_exprs'])

    def test_all_c08_saves_save_slot_set_autosave_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_set_autosave_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2736']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_set_autosave_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_saves_save_slot_is_autosave_state('), state_text.index('static func source_saves_save_slot_set_autosave_state('))
        self.assertLess(state_text.index('static func source_saves_save_slot_set_autosave_state('), state_text.index('static func source_saves_save_slot_is_being_played_state('))
        self.assertIn('static func source_saves_save_slot_set_autosave_state(file_path: String, save: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_set_autosave(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotSetAutosaveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_SET_AUTOSAVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
