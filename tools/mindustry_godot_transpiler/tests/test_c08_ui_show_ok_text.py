import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowOkTextProof.gd'

PROOF_KEYS = ['ops_order_single_ok_button_before_show', 'title_null_illegal_argument_before_ops', 'fixed_width500_center_align', 'ok_hide_before_confirmed', 'confirmed_null_throws_after_hide', 'no_keydown_enter_escape_back_noop', 'text_null_bundle_fallback_ok_resolves', 'show_throw_after_initializer_not_shown']

EXPECTED_EXPRS = ['    public void showOkText(String title, String text, Runnable confirmed){', '        dialog.cont.add(text).width(500f).wrap().pad(4f).get().setAlignment(Align.center, Align.center);', '        dialog.buttons.button("@ok", () -> {']

DEFERRED_EXPRS = ['        BaseDialog dialog = new BaseDialog(title);', '        dialog.buttons.defaults().size(200f, 54f).pad(2f);', '        dialog.setFillParent(false);', '            dialog.hide();', '            confirmed.run();', '        });', '        dialog.show();']

INPUT_SYMBOLS = ['source_ui_show_ok_text_state_input.title', 'source_ui_show_ok_text_state_input.text', 'source_ui_show_ok_text_state_input.bundle_texts', 'source_ui_show_ok_text_state_input.confirmed_present', 'source_ui_show_ok_text_state_input.confirmed_throws', 'source_ui_show_ok_text_state_input.event', 'source_ui_show_ok_text_state_input.show_throws', 'source_ui_show_ok_text_state_result.ops', 'source_ui_show_ok_text_state_result.dialog', 'source_ui_show_ok_text_state_result.title', 'source_ui_show_ok_text_state_result.title_display', 'source_ui_show_ok_text_state_result.text_display', 'source_ui_show_ok_text_state_result.ok_display', 'source_ui_show_ok_text_state_result.cont_width', 'source_ui_show_ok_text_state_result.label_align', 'source_ui_show_ok_text_state_result.line_align', 'source_ui_show_ok_text_state_result.buttons_default_size', 'source_ui_show_ok_text_state_result.buttons_default_pad', 'source_ui_show_ok_text_state_result.fill_parent', 'source_ui_show_ok_text_state_result.fill_parent_ctor', 'source_ui_show_ok_text_state_result.title_align', 'source_ui_show_ok_text_state_result.title_image_color', 'source_ui_show_ok_text_state_result.title_image_height', 'source_ui_show_ok_text_state_result.title_image_pad', 'source_ui_show_ok_text_state_result.should_pause', 'source_ui_show_ok_text_state_result.hidden_listener_registered', 'source_ui_show_ok_text_state_result.shown_listener_registered', 'source_ui_show_ok_text_state_result.shown', 'source_ui_show_ok_text_state_result.hidden', 'source_ui_show_ok_text_state_result.hide_posted', 'source_ui_show_ok_text_state_result.confirmed_run', 'source_ui_show_ok_text_state_result.bundle_lookups', 'source_ui_show_ok_text_state_result.thrown_error', 'source_ui_show_ok_text_state_result.thrown_stage']


class C08UIShowOkTextTests(unittest.TestCase):
    def test_c08_ui_show_ok_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showOkText(String, String, Runnable)', ledger['N2937']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2937']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_ok_text_state', ledger['N2937']['godot_owner'])
        self.assertIn('/root/C08UIShowOkTextProof', ledger['N2937']['runtime_proof'])
        for name in ['test_c08_ui_show_ok_text_registration', 'test_all_c08_ui_show_ok_text_input_evidence_is_exact', 'test_ui_show_ok_text_state', 'test_reference_graph_and_actual_c08_ui_show_ok_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2937']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_ok_text_state'))
        self.assertTrue(ledger['N2937']['deferred_exprs'])

    def test_all_c08_ui_show_ok_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_ok_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2937']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2937']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_ok_text_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_ok_text_state(', state)
        self.assertLess(state.index('static func source_ui_announce_duration_state('), state.index('static func source_ui_show_ok_text_state('))
        self.assertLess(state.index('static func source_ui_show_ok_text_state('), state.index('static func source_ui_hide_follow_up_menu_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_ok_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowOkTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_OK_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
