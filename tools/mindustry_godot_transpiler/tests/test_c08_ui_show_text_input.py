import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowTextInputProof.gd'

PROOF_KEYS = ['mobile_bundle_and_text_input_fields', 'mobile_null_text_before_title_and_at_sign_key', 'mobile_null_callbacks_setup_and_accepted_canceled_throw', 'nonmobile_dialog_setup_ops_and_label_bundle_fallback', 'nonmobile_null_title_illegal_argument_and_null_text_label', 'nonmobile_def_null_throws_after_show_focus_cursor_utf16', 'cancel_ok_callback_before_hide_and_throw_no_hide', 'enter_empty_asymmetry_back_post_hide_and_ok_disabled']

EXPECTED_EXPRS = ['    public void showTextInput(String titleText, String text, int textLength, String def, boolean numbers, boolean allowEmpty, Cons<String> confirmed, Runnable closed){', '        if(mobile){', '            var description = (text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text);', '            var empty = allowEmpty;', '            Core.input.getTextInput(new TextInput(){{', '                this.title = (titleText.startsWith("@") ? Core.bundle.get(titleText.substring(1)) : titleText);', '                this.text = def;', '                this.numeric = numbers;', '                this.maxLength = textLength;', '                this.accepted = confirmed;', '                this.canceled = closed;', '                this.allowEmpty = empty;', '                this.message = description;', '            }});', '            new Dialog(titleText){{', '                cont.margin(30).add(text).padRight(6f);', '                TextFieldFilter filter = numbers ? TextFieldFilter.digitsOnly : (f, c) -> true;', '                TextField field = cont.field(def, t -> {}).size(330f, 50f).get();', '                field.setMaxLength(textLength);', '                field.setFilter(filter);', '                buttons.defaults().size(120, 54).pad(4);', '                buttons.button("@cancel", () -> {', '                    closed.run();', '                buttons.button("@ok", () -> {', '                    confirmed.get(field.getText());', '                }).disabled(b -> !allowEmpty && field.getText().isEmpty());', '                keyDown(KeyCode.enter, () -> {', '                    String text = field.getText();', '                    if(allowEmpty || !text.isEmpty()){', '                        confirmed.get(text);', '                closeOnBack(closed);', '                Core.scene.setKeyboardFocus(field);', '                field.setCursorPosition(def.length());']

INPUT_SYMBOLS = ['source_ui_show_text_input_state_input.mobile', 'source_ui_show_text_input_state_input.title_text', 'source_ui_show_text_input_state_input.text', 'source_ui_show_text_input_state_input.text_length', 'source_ui_show_text_input_state_input.def', 'source_ui_show_text_input_state_input.numbers', 'source_ui_show_text_input_state_input.allow_empty', 'source_ui_show_text_input_state_input.confirmed', 'source_ui_show_text_input_state_input.closed', 'source_ui_show_text_input_state_input.bundle_texts', 'source_ui_show_text_input_state_input.event', 'source_ui_show_text_input_state_input.field_text', 'source_ui_show_text_input_state_input.callback_throws', 'source_ui_show_text_input_state_result.ops', 'source_ui_show_text_input_state_result.leg', 'source_ui_show_text_input_state_result.thrown_error', 'source_ui_show_text_input_state_result.thrown_stage', 'source_ui_show_text_input_state_result.description', 'source_ui_show_text_input_state_result.title', 'source_ui_show_text_input_state_result.title_display', 'source_ui_show_text_input_state_result.cont_text_display', 'source_ui_show_text_input_state_result.text_input', 'source_ui_show_text_input_state_result.dialog', 'source_ui_show_text_input_state_result.filter', 'source_ui_show_text_input_state_result.field_initial_text', 'source_ui_show_text_input_state_result.ok_disabled', 'source_ui_show_text_input_state_result.confirmed_called', 'source_ui_show_text_input_state_result.confirmed_arg', 'source_ui_show_text_input_state_result.closed_called', 'source_ui_show_text_input_state_result.hidden', 'source_ui_show_text_input_state_result.hide_posted', 'source_ui_show_text_input_state_result.shown', 'source_ui_show_text_input_state_result.keyboard_focus', 'source_ui_show_text_input_state_result.cursor_position', 'source_ui_show_text_input_state_result.bundle_lookups']


class C08UIShowTextInputTests(unittest.TestCase):
    def test_c08_ui_show_text_input_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showTextInput(String,String,int,String,boolean,boolean,Cons<String>,Runnable)', ledger['N2912']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2912']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_text_input_state', ledger['N2912']['godot_owner'])
        self.assertIn('/root/C08UIShowTextInputProof', ledger['N2912']['runtime_proof'])
        for name in ['test_c08_ui_show_text_input_registration', 'test_all_c08_ui_show_text_input_input_evidence_is_exact', 'test_ui_show_text_input_state', 'test_reference_graph_and_actual_c08_ui_show_text_input']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2912']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_text_input_state'))
        self.assertTrue(ledger['N2912']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2912']['deferred_exprs']))

    def test_all_c08_ui_show_text_input_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_text_input_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2912']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_text_input_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_text_input_state(', state)
        self.assertLess(state.index('static func source_ui_load_and_text_state('), state.index('static func source_ui_show_text_input_state('))
        self.assertLess(state.index('static func source_ui_show_text_input_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_text_input(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowTextInputProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_TEXT_INPUT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
