import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSlotCautiousLoadProof.gd'

PROOF_KEYS = ['missing_filtered', 'confirm_op', 'run_op', 'duplicates_kept', 'installed_removed_all', 'input_not_mutated', 'joined_text', 'empty_meta_runs']
EXPECTED_EXPRS = ['        public void cautiousLoad(Runnable run){', '            Seq<String> mods = Seq.with(getMods());', '            mods.removeAll(Vars.mods.getModStrings());', '            if(!mods.isEmpty()){', '                ui.showConfirm("@warning", Core.bundle.format("mod.missing", mods.toString("\\n")), run);', '                run.run();']
SYMBOLS = ['source_saves_save_slot_cautious_load_state_input.meta_mods', 'source_saves_save_slot_cautious_load_state_input.installed_mods', 'source_saves_save_slot_cautious_load_state_input.bundle_template', 'source_saves_save_slot_cautious_load_state_result.missing', 'source_saves_save_slot_cautious_load_state_result.confirmed', 'source_saves_save_slot_cautious_load_state_result.ops']


class C08SavesSaveSlotCautiousLoadTests(unittest.TestCase):
    def test_c08_saves_save_slot_cautious_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.SaveSlot.cautiousLoad(Runnable)', ledger['N2743']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2743']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_slot_cautious_load_state', ledger['N2743']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSlotCautiousLoadProof', ledger['N2743']['runtime_proof'])
        for name in ['test_c08_saves_save_slot_cautious_load_registration', 'test_all_c08_saves_save_slot_cautious_load_input_evidence_is_exact', 'test_saves_save_slot_cautious_load_state', 'test_reference_graph_and_actual_c08_saves_save_slot_cautious_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2743']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_cautious_load_state'))
        self.assertTrue(ledger['N2743']['deferred_exprs'])

    def test_all_c08_saves_save_slot_cautious_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_slot_cautious_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2743']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_slot_cautious_load_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_saves_save_slot_cautious_load_state(', state)
        self.assertLess(state.index('static func source_saves_save_slot_get_map_state('), state.index('static func source_saves_save_slot_cautious_load_state('))
        self.assertLess(state.index('static func source_saves_save_slot_cautious_load_state('), state.index('static func source_saves_save_slot_get_name_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_slot_cautious_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSlotCautiousLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SLOT_CAUTIOUS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
