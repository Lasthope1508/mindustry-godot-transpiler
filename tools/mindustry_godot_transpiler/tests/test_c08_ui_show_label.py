import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowLabelProof.gd'

PROOF_KEYS = ['show_reused_label_five_fields_ops_order_add', 'delete_leg_removes_from_map_then_label_remove', 'delete_missing_id_noop_remove_throw_map_erased', 'create_leg_supplier_puts_new_label_stored_null_overwritten', 'byte_flags_wrap_256_128_negative', 'duration_position_verbatim_negative_nan_text_raw', 'add_throw_map_and_fields_already_updated', 'created_null_label_npe_at_x_assign_map_holds_null']

EXPECTED_EXPRS = ['    public void showLabel(@Nullable String info, int id, float duration, float worldx, float worldy, int flags){', '        if(info == null){ // null info allows deletion of old labels provided they have ids', '            var label = labels.remove(id);', '            if(label != null) label.remove();', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', '        label.x = worldx;', '        label.y = worldy;', '        label.text = info;', '        label.flags = (byte)flags; // flag | flag2 at call site turns it into an int so the flags param here has to be int or casting has to be done at every call site', '        label.duration = duration;', '        label.add();']

DEFERRED_EXPRS = ['            return;']

INPUT_SYMBOLS = ['source_ui_show_label_state_input.info', 'source_ui_show_label_state_input.id', 'source_ui_show_label_state_input.duration', 'source_ui_show_label_state_input.worldx', 'source_ui_show_label_state_input.worldy', 'source_ui_show_label_state_input.flags', 'source_ui_show_label_state_input.labels', 'source_ui_show_label_state_input.created_label', 'source_ui_show_label_state_input.label_remove_throws', 'source_ui_show_label_state_input.label_add_throws', 'source_ui_show_label_state_result.ops', 'source_ui_show_label_state_result.label', 'source_ui_show_label_state_result.labels', 'source_ui_show_label_state_result.label_created', 'source_ui_show_label_state_result.label_reused', 'source_ui_show_label_state_result.deleted_label', 'source_ui_show_label_state_result.deleted_label_removed', 'source_ui_show_label_state_result.added', 'source_ui_show_label_state_result.flags_byte', 'source_ui_show_label_state_result.text', 'source_ui_show_label_state_result.duration', 'source_ui_show_label_state_result.thrown_error', 'source_ui_show_label_state_result.thrown_stage']


class C08UIShowLabelTests(unittest.TestCase):
    def test_c08_ui_show_label_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showLabel(String,int,float,float,float,int)', ledger['N2929']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2929']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_label_state', ledger['N2929']['godot_owner'])
        self.assertIn('/root/C08UIShowLabelProof', ledger['N2929']['runtime_proof'])
        for name in ['test_c08_ui_show_label_registration', 'test_all_c08_ui_show_label_input_evidence_is_exact', 'test_ui_show_label_state', 'test_reference_graph_and_actual_c08_ui_show_label']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2929']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_label_state'))
        self.assertTrue(ledger['N2929']['deferred_exprs'])

    def test_all_c08_ui_show_label_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_label_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2929']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2929']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_label_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_label_state(', state)
        self.assertLess(state.index('static func source_ui_show_info_popup_state('), state.index('static func source_ui_show_label_state('))
        self.assertLess(state.index('static func source_ui_show_label_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_label(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowLabelProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_LABEL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
