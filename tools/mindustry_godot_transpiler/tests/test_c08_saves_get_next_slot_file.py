import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesGetNextSlotFileProof.gd'

PROOF_KEYS = ['empty_dir_zero', 'first_taken', 'gap_used', 'all_taken_next', 'other_dir_ignored', 'other_extension_ignored', 'index_matches', 'extension_used']

EXPECTED_EXPRS = ['    public Fi getNextSlotFile(){', '        while((file = saveDirectory.child(i + "." + saveExtension)).exists()){', '            i ++;']

INPUT_SYMBOLS = ['source_saves_get_next_slot_file_input.save_dir', 'source_saves_get_next_slot_file_input.extension', 'source_saves_get_next_slot_file_input.existing_files', 'source_saves_get_next_slot_file_result.file', 'source_saves_get_next_slot_file_result.index']


class C08SavesGetNextSlotFileTests(unittest.TestCase):
    def test_c08_saves_get_next_slot_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.getNextSlotFile()', ledger['N2730']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2730']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_get_next_slot_file_state', ledger['N2730']['godot_owner'])
        self.assertIn('/root/C08SavesGetNextSlotFileProof', ledger['N2730']['runtime_proof'])
        for name in ['test_c08_saves_get_next_slot_file_registration', 'test_all_c08_saves_get_next_slot_file_input_evidence_is_exact', 'test_saves_get_next_slot_file_state', 'test_reference_graph_and_actual_c08_saves_get_next_slot_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2730']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_get_next_slot_file_state'))
        self.assertTrue(ledger['N2730']['deferred_exprs'])

    def test_all_c08_saves_get_next_slot_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_get_next_slot_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2730']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_get_next_slot_file_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_saves_get_sector_file_state('), state_text.index('static func source_saves_get_next_slot_file_state('))
        self.assertLess(state_text.index('static func source_saves_get_next_slot_file_state('), state_text.index('static func source_saves_get_save_slots_state('))
        self.assertIn('static func source_saves_get_next_slot_file_state(save_dir: String, extension: String, existing_files: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_get_next_slot_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesGetNextSlotFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_GET_NEXT_SLOT_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
