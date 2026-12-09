import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAVES_STATE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotGetDateProof.gd'

PROOF_KEYS = ['saves_save_slot_get_date_basic', 'saves_save_slot_get_date_other', 'saves_save_slot_get_date_empty', 'saves_save_slot_get_date_is_string', 'saves_save_slot_get_date_idempotent', 'saves_save_slot_get_date_returns_string', 'saves_save_slot_get_date_result_has_key', 'saves_save_slot_get_date_result_size_one']

EXPECTED_EXPRS = [
    '        public String getDate(){',
    '            return dateFormat.format(new Date(meta.timestamp));',
    "    public class SaveSlot{",
]

INPUT_SYMBOLS = ['source_saves_save_slot_get_date_input.formatted_date', 'source_saves_save_slot_get_date_result.date']


class C08SavesSaveSlotGetDateTests(unittest.TestCase):
    def test_c08_saves_save_slot_get_date_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Saves.SaveSlot.getDate() (core/src/mindustry/game/Saves.java) is one of the fifteen
        # bundled methods of N2632 (batch C8-31,
        # C8-29 SLOT-A14, Tier A,
        # draft section 1 -- the whole SaveSlot singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2632 ports Saves.SaveSlot.index(), Saves.SaveSlot.previewFile(), Saves.SaveSlot.loadPreviewFile(), Saves.SaveSlot.isHidden(), Saves.SaveSlot.getPlayTime(), Saves.SaveSlot.getTimestamp(), Saves.SaveSlot.getDate(), Saves.SaveSlot.getMap(), Saves.SaveSlot.getName(), Saves.SaveSlot.getMods(), Saves.SaveSlot.getSector(), Saves.SaveSlot.isSector(), Saves.SaveSlot.mode(), Saves.SaveSlot.getBuild(), Saves.SaveSlot.getWave()):
        #     public String getDate(){
        #         return dateFormat.format(new Date(meta.timestamp));
        # The N2632 ledger entry is shared by all fifteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631).
        self.assertIn(
            'Saves.SaveSlot.getDate()',
            ledger['N2632']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2632']['source_symbols'])
        self.assertIn(
            'SourceSavesState.source_saves_save_slot_get_date_state',
            ledger['N2632']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SavesSaveSlotGetDateProof',
            ledger['N2632']['runtime_proof'],
        )
        for name in ['test_c08_saves_save_slot_get_date_registration', 'test_all_c08_saves_save_slot_get_date_input_evidence_is_exact', 'test_saves_save_slot_get_date_state', 'test_reference_graph_and_actual_c08_saves_save_slot_get_date']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2632']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_get_date_state'))
        self.assertTrue(ledger['N2632']['deferred_exprs'])

    def test_all_c08_saves_save_slot_get_date_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_get_date_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2632']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_get_date_state(self):
        state = SAVES_STATE.read_text(encoding='utf-8')
        # Saves.SaveSlot.getDate() (core/src/mindustry/game/Saves.java)
        # GD does NOT re-format: dateFormat is SimpleDateFormat.getDateTimeInstance() (locale-dependent, no exact GD equivalent) -- the frame hands the formatted string.
        for line in [
        "static func source_saves_save_slot_get_date_state(formatted_date: String) -> Dictionary:",
'\treturn {"date": formatted_date}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # and before static func source_saves_save_slot_get_map_state(map_name: Variant) -> Dictionary:.
        self.assertLess(
            state.index("static func source_saves_save_slot_get_date_state(formatted_date: String) -> Dictionary:"),
            state.index("static func source_saves_save_slot_get_map_state(map_name: Variant) -> Dictionary:"),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_get_date(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotGetDateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_GET_DATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
