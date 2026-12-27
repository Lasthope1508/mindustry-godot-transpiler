import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowInfoPopupProof.gd'

PROOF_KEYS = ['show_ops_put_before_old_remove_align_pad_scene_add', 'delete_leg_removes_by_id_then_table_no_create', 'delete_null_id_npe_objectmap_missing_id_noop', 'anonymous_null_id_not_registered_still_shown', 'update_lambda_menu_removes_table_and_evicts_id', 'actions_delay_remove_run_evicts_duration_align_pad_verbatim', 'replaced_old_lambda_evicts_newer_mapping_by_id', 'scene_add_throw_map_new_old_removed_bundle']

EXPECTED_EXPRS = ['    public void showInfoPopup(@Nullable String info, @Nullable String id, float duration, int align, int top, int left, int bottom, int right){', '        if(info == null){ // null info allows deletion of old popups provided they have ids', '            var table = popups.remove(id);', '            if(table != null) table.remove();', '        if(id != null){', '            Table old = popups.put(id, table);', '            if(old != null) old.remove();', '            if(state.isMenu()){', '                table.remove();', '                if(id != null) popups.remove(id);', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);']

DEFERRED_EXPRS = ['        Table table = new Table();', '        table.setFillParent(true);', '        table.touchable = Touchable.disabled;', '        table.update(() -> {', '        Core.scene.add(table);', '            return;', '        });']

INPUT_SYMBOLS = ['source_ui_show_info_popup_state_input.info', 'source_ui_show_info_popup_state_input.id', 'source_ui_show_info_popup_state_input.duration', 'source_ui_show_info_popup_state_input.align', 'source_ui_show_info_popup_state_input.top', 'source_ui_show_info_popup_state_input.left', 'source_ui_show_info_popup_state_input.bottom', 'source_ui_show_info_popup_state_input.right', 'source_ui_show_info_popup_state_input.bundle_texts', 'source_ui_show_info_popup_state_input.popups', 'source_ui_show_info_popup_state_input.scene_add_throws', 'source_ui_show_info_popup_state_input.menu_at_update', 'source_ui_show_info_popup_state_input.actions_expired', 'source_ui_show_info_popup_state_input.replaced_before_event', 'source_ui_show_info_popup_state_result.ops', 'source_ui_show_info_popup_state_result.table', 'source_ui_show_info_popup_state_result.info_display', 'source_ui_show_info_popup_state_result.duration', 'source_ui_show_info_popup_state_result.align', 'source_ui_show_info_popup_state_result.pad', 'source_ui_show_info_popup_state_result.popups', 'source_ui_show_info_popup_state_result.popup_registered', 'source_ui_show_info_popup_state_result.old_table_removed', 'source_ui_show_info_popup_state_result.deleted_table', 'source_ui_show_info_popup_state_result.deleted_table_removed', 'source_ui_show_info_popup_state_result.update_registered', 'source_ui_show_info_popup_state_result.table_removed_by_update', 'source_ui_show_info_popup_state_result.mapping_evicted_by_update', 'source_ui_show_info_popup_state_result.table_removed_by_actions', 'source_ui_show_info_popup_state_result.mapping_evicted_by_run', 'source_ui_show_info_popup_state_result.newer_mapping_evicted', 'source_ui_show_info_popup_state_result.added_to_scene', 'source_ui_show_info_popup_state_result.thrown_error', 'source_ui_show_info_popup_state_result.thrown_stage']


class C08UIShowInfoPopupTests(unittest.TestCase):
    def test_c08_ui_show_info_popup_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showInfoPopup(String,String,float,int,int,int,int,int)', ledger['N2928']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2928']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_info_popup_state', ledger['N2928']['godot_owner'])
        self.assertIn('/root/C08UIShowInfoPopupProof', ledger['N2928']['runtime_proof'])
        for name in ['test_c08_ui_show_info_popup_registration', 'test_all_c08_ui_show_info_popup_input_evidence_is_exact', 'test_ui_show_info_popup_state', 'test_reference_graph_and_actual_c08_ui_show_info_popup']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2928']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_info_popup_state'))
        self.assertTrue(ledger['N2928']['deferred_exprs'])
        self.assertTrue(any('N2926' in d for d in ledger['N2928']['deferred_exprs']))

    def test_all_c08_ui_show_info_popup_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_info_popup_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2928']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2928']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_info_popup_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_info_popup_state(', state)
        self.assertLess(state.index('static func source_ui_show_info_toast_state('), state.index('static func source_ui_show_info_popup_state('))
        self.assertLess(state.index('static func source_ui_show_info_popup_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_info_popup(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowInfoPopupProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_INFO_POPUP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
