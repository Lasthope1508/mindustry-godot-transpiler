import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowExceptionTextProof.gd'

PROOF_KEYS = ['loadfrag_null_absolute_noop', 'hide_before_dialog_throw_and_exc_null_npe', 'ops_order_fill_parent_title_image_text', 'bundle_explicit_get_no_raw_fallback', 'text_null_npe_mid_initializer_message_suffix', 'collapser_collapsed_details_toggle_ok_no_pad', 'ok_back_enter_events', 'show_throw_after_initializer_not_shown']

EXPECTED_EXPRS = ['    public void showException(String text, Throwable exc){', '        if(loadfrag == null) return;', '            String message = Strings.getFinalMessage(exc);', '            cont.add("@error.title").colspan(2);', '            cont.row();', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', '            cont.button("@details", Styles.togglet, col::toggle).size(180f, 50f).checked(b -> !col.isCollapsed()).fillX().right();', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', '            cont.add(col).colspan(2).pad(2);']

DEFERRED_EXPRS = ['        loadfrag.hide();', '        new Dialog(""){{', '            setFillParent(true);', '            cont.margin(15);', '            cont.image().width(300f).pad(2).colspan(2).height(4f).color(Color.scarlet);', '            closeOnBack();', '        }}.show();']

INPUT_SYMBOLS = ['source_ui_show_exception_text_state_input.loadfrag_present', 'source_ui_show_exception_text_state_input.loadfrag_hide_throws', 'source_ui_show_exception_text_state_input.text', 'source_ui_show_exception_text_state_input.exc_present', 'source_ui_show_exception_text_state_input.exc_messages', 'source_ui_show_exception_text_state_input.neat_error', 'source_ui_show_exception_text_state_input.bundle_texts', 'source_ui_show_exception_text_state_input.event', 'source_ui_show_exception_text_state_input.show_throws', 'source_ui_show_exception_text_state_result.ops', 'source_ui_show_exception_text_state_result.dialog', 'source_ui_show_exception_text_state_result.message', 'source_ui_show_exception_text_state_result.composed_text', 'source_ui_show_exception_text_state_result.text_display', 'source_ui_show_exception_text_state_result.error_title_display', 'source_ui_show_exception_text_state_result.details_display', 'source_ui_show_exception_text_state_result.ok_display', 'source_ui_show_exception_text_state_result.fill_parent', 'source_ui_show_exception_text_state_result.cont_margin', 'source_ui_show_exception_text_state_result.image_width', 'source_ui_show_exception_text_state_result.image_pad', 'source_ui_show_exception_text_state_result.image_colspan', 'source_ui_show_exception_text_state_result.image_height', 'source_ui_show_exception_text_state_result.image_color', 'source_ui_show_exception_text_state_result.text_colspan', 'source_ui_show_exception_text_state_result.wrap', 'source_ui_show_exception_text_state_result.grow_x', 'source_ui_show_exception_text_state_result.label_align', 'source_ui_show_exception_text_state_result.collapser_collapsed', 'source_ui_show_exception_text_state_result.collapser_margin', 'source_ui_show_exception_text_state_result.collapser_text', 'source_ui_show_exception_text_state_result.collapser_color', 'source_ui_show_exception_text_state_result.details_size', 'source_ui_show_exception_text_state_result.details_checked', 'source_ui_show_exception_text_state_result.ok_size', 'source_ui_show_exception_text_state_result.ok_has_pad', 'source_ui_show_exception_text_state_result.shown', 'source_ui_show_exception_text_state_result.hidden', 'source_ui_show_exception_text_state_result.hide_posted', 'source_ui_show_exception_text_state_result.bundle_lookups', 'source_ui_show_exception_text_state_result.thrown_error', 'source_ui_show_exception_text_state_result.thrown_stage']


class C08UIShowExceptionTextTests(unittest.TestCase):
    def test_c08_ui_show_exception_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showException(String, Throwable)', ledger['N2931']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2931']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_exception_text_state', ledger['N2931']['godot_owner'])
        self.assertIn('/root/C08UIShowExceptionTextProof', ledger['N2931']['runtime_proof'])
        for name in ['test_c08_ui_show_exception_text_registration', 'test_all_c08_ui_show_exception_text_input_evidence_is_exact', 'test_ui_show_exception_text_state', 'test_reference_graph_and_actual_c08_ui_show_exception_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2931']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_exception_text_state'))
        self.assertTrue(ledger['N2931']['deferred_exprs'])

    def test_all_c08_ui_show_exception_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_exception_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2931']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2931']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_exception_text_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_exception_text_state(', state)
        self.assertLess(state.index('static func source_ui_show_startup_info_state('), state.index('static func source_ui_show_exception_text_state('))
        self.assertLess(state.index('static func source_ui_show_exception_text_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_exception_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowExceptionTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_EXCEPTION_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
