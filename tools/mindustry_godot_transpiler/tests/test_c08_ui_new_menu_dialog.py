import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UINewMenuDialogProof.gd'

PROOF_KEYS = ['ops_order_frame_pane_buttons_no_show', 'title_null_illegal_argument_before_ops', 'options_null_npe_after_message_no_pane_add', 'empty_row_null_cell_option_numbering', 'width_math_last_width_negative_len', 'bundle_lookups_title_message_buttons', 'button_event_listener_option_dialog', 'listener_null_throw_after_construction']

EXPECTED_EXPRS = ['    public Dialog newMenuDialog(String title, String message, String[][] options, Cons2<Integer, Dialog> buttonListener){', '        return new Dialog(title){{', '            removeChild(titleTable);', '            cont.add(titleTable).width(400f);', '            cont.image().width(400f).pad(2).colspan(2).height(4f).color(Pal.accent).bottom();', '            cont.pane(table -> {', '                table.add(message).width(400f).wrap().get().setAlignment(Align.center);', '                table.row();', '                int option = 0;', '                for(var optionsRow : options){', '                    if(optionsRow.length == 0) continue;', '                    Table buttonRow = table.row().table().get().row();', '                    int fullWidth = 400 - (optionsRow.length - 1) * 8; // adjust to count padding as well', '                    int width = fullWidth / optionsRow.length;', '                    int lastWidth = fullWidth - width * (optionsRow.length - 1); // take the rest of space for uneven table', '                    for(int i = 0; i < optionsRow.length; i++){', '                        if(optionsRow[i] == null) continue;', '                        String optionName = optionsRow[i];', '                        int finalOption = option;', '                        buttonRow.button(optionName, () -> buttonListener.get(finalOption, this))', '                                .size(i == optionsRow.length - 1 ? lastWidth : width, 50).pad(4);', '                        option++;', '            }).growX();', '        }};']

DEFERRED_EXPRS = ['            setFillParent(true);', '            cont.row();', '                    }', '                }', '    }']

INPUT_SYMBOLS = ['source_ui_new_menu_dialog_state_input.title', 'source_ui_new_menu_dialog_state_input.message', 'source_ui_new_menu_dialog_state_input.options', 'source_ui_new_menu_dialog_state_input.bundle_texts', 'source_ui_new_menu_dialog_state_input.listener_present', 'source_ui_new_menu_dialog_state_input.listener_throws', 'source_ui_new_menu_dialog_state_input.event_option', 'source_ui_new_menu_dialog_state_result.ops', 'source_ui_new_menu_dialog_state_result.dialog', 'source_ui_new_menu_dialog_state_result.title', 'source_ui_new_menu_dialog_state_result.title_display', 'source_ui_new_menu_dialog_state_result.message', 'source_ui_new_menu_dialog_state_result.message_display', 'source_ui_new_menu_dialog_state_result.message_width', 'source_ui_new_menu_dialog_state_result.label_align', 'source_ui_new_menu_dialog_state_result.line_align', 'source_ui_new_menu_dialog_state_result.fill_parent', 'source_ui_new_menu_dialog_state_result.title_table_width', 'source_ui_new_menu_dialog_state_result.image_width', 'source_ui_new_menu_dialog_state_result.image_pad', 'source_ui_new_menu_dialog_state_result.image_colspan', 'source_ui_new_menu_dialog_state_result.image_height', 'source_ui_new_menu_dialog_state_result.image_color', 'source_ui_new_menu_dialog_state_result.image_bottom', 'source_ui_new_menu_dialog_state_result.pane_added', 'source_ui_new_menu_dialog_state_result.pane_grow_x', 'source_ui_new_menu_dialog_state_result.buttons', 'source_ui_new_menu_dialog_state_result.rows', 'source_ui_new_menu_dialog_state_result.option_count', 'source_ui_new_menu_dialog_state_result.bundle_lookups', 'source_ui_new_menu_dialog_state_result.shown', 'source_ui_new_menu_dialog_state_result.returned', 'source_ui_new_menu_dialog_state_result.listener_called', 'source_ui_new_menu_dialog_state_result.listener_option', 'source_ui_new_menu_dialog_state_result.thrown_error', 'source_ui_new_menu_dialog_state_result.thrown_stage']


class C08UINewMenuDialogTests(unittest.TestCase):
    def test_c08_ui_new_menu_dialog_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.newMenuDialog(String, String, String[][], Cons2<Integer, Dialog>)', ledger['N2938']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2938']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_new_menu_dialog_state', ledger['N2938']['godot_owner'])
        self.assertIn('/root/C08UINewMenuDialogProof', ledger['N2938']['runtime_proof'])
        for name in ['test_c08_ui_new_menu_dialog_registration', 'test_all_c08_ui_new_menu_dialog_input_evidence_is_exact', 'test_ui_new_menu_dialog_state', 'test_reference_graph_and_actual_c08_ui_new_menu_dialog']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2938']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_new_menu_dialog_state'))
        self.assertTrue(ledger['N2938']['deferred_exprs'])

    def test_all_c08_ui_new_menu_dialog_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_new_menu_dialog_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2938']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2938']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_new_menu_dialog_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_new_menu_dialog_state(', state)
        self.assertLess(state.index('static func source_ui_show_ok_text_state('), state.index('static func source_ui_new_menu_dialog_state('))
        self.assertLess(state.index('static func source_ui_new_menu_dialog_state('), state.index('static func source_ui_hide_follow_up_menu_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_new_menu_dialog(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UINewMenuDialogProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_NEW_MENU_DIALOG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
