import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotLoadContextProof.gd'

PROOF_KEYS = ['saves_save_slot_load_context_ops', 'saves_save_slot_load_context_current', 'saves_save_slot_load_context_total', 'saves_save_slot_load_context_load_throw', 'saves_save_slot_load_context_preview_throw_persists', 'saves_save_slot_load_context_keys', 'saves_save_slot_load_context_repeatable', 'saves_save_slot_load_context_not_empty']

EXPECTED_EXPRS = ['        public void load(WorldContext context) throws SaveException{', '                SaveIO.load(file, context);', '                meta = SaveIO.getMeta(file);', '                current = this;', '                totalPlaytime = meta.timePlayed;', '                savePreview();', '            }catch(Throwable e){', '                throw new SaveException(e);']

INPUT_SYMBOLS = ['source_saves_save_slot_load_context_state_input.slot', 'source_saves_save_slot_load_context_state_input.file', 'source_saves_save_slot_load_context_state_input.context', 'source_saves_save_slot_load_context_state_input.throws_at', 'source_saves_save_slot_load_context_state_input.meta', 'source_saves_save_slot_load_context_state_input.current', 'source_saves_save_slot_load_context_state_input.total_playtime', 'source_saves_save_slot_load_context_state_result.ops', 'source_saves_save_slot_load_context_state_result.meta', 'source_saves_save_slot_load_context_state_result.current', 'source_saves_save_slot_load_context_state_result.total_playtime', 'source_saves_save_slot_load_context_state_result.throws', 'source_saves_save_slot_load_context_state_result.error']


class C08SavesSaveSlotLoadContextTests(unittest.TestCase):
    def test_c08_saves_save_slot_load_context_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.load(WorldContext)', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_load_context_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotLoadContextProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_load_context_registration', 'test_all_c08_saves_save_slot_load_context_input_evidence_is_exact', 'test_saves_save_slot_load_context_state', 'test_reference_graph_and_actual_c08_saves_save_slot_load_context']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_load_context_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_saves_save_slot_load_context_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_load_context_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_load_context_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_save_slot_load_context_state(slot: Dictionary, file: String, context: Variant, throws_at: String, meta: Dictionary, current: Variant, total_playtime: int) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_saves_save_slot_load_state("),
            state.index("static func source_saves_save_slot_load_context_state("),
        )
        self.assertLess(
            state.index("static func source_saves_save_slot_load_context_state("),
            state.index("static func source_saves_save_slot_save_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_load_context(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotLoadContextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_LOAD_CONTEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
