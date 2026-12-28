import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowInfoTextProof.gd'

PROOF_KEYS = ['ops_order_margin15_left_cell_before_show', 'title_null_illegal_argument_before_ops', 'title_bundle_resolves_raw_fallback', 'align_left_fixed_both_axes_cell_left', 'text_null_empty_bundle_raw_fallback', 'ok_button_hides_synchronously', 'back_posts_hide_enter_does_not_close', 'show_throw_after_initializer_not_shown']

EXPECTED_EXPRS = ['    public void showInfoText(String titleText, String text){', '        new Dialog(titleText){{', '            cont.margin(15).add(text).width(400f).wrap().left().get().setAlignment(Align.left, Align.left);']

DEFERRED_EXPRS = ['            buttons.button("@ok", this::hide).size(110, 50).pad(4);', '            closeOnBack();', '        }}.show();']

INPUT_SYMBOLS = ['source_ui_show_info_text_state_input.title_text', 'source_ui_show_info_text_state_input.text', 'source_ui_show_info_text_state_input.bundle_texts', 'source_ui_show_info_text_state_input.event', 'source_ui_show_info_text_state_input.show_throws', 'source_ui_show_info_text_state_result.ops', 'source_ui_show_info_text_state_result.dialog', 'source_ui_show_info_text_state_result.title', 'source_ui_show_info_text_state_result.title_display', 'source_ui_show_info_text_state_result.text_display', 'source_ui_show_info_text_state_result.ok_display', 'source_ui_show_info_text_state_result.cont_margin', 'source_ui_show_info_text_state_result.label_width', 'source_ui_show_info_text_state_result.wrap', 'source_ui_show_info_text_state_result.cell_align', 'source_ui_show_info_text_state_result.label_align', 'source_ui_show_info_text_state_result.line_align', 'source_ui_show_info_text_state_result.ok_size', 'source_ui_show_info_text_state_result.ok_pad', 'source_ui_show_info_text_state_result.shown', 'source_ui_show_info_text_state_result.hidden', 'source_ui_show_info_text_state_result.hide_posted', 'source_ui_show_info_text_state_result.enter_closes', 'source_ui_show_info_text_state_result.hidden_listener_registered', 'source_ui_show_info_text_state_result.fill_parent', 'source_ui_show_info_text_state_result.bundle_lookups', 'source_ui_show_info_text_state_result.thrown_error', 'source_ui_show_info_text_state_result.thrown_stage']


class C08UIShowInfoTextTests(unittest.TestCase):
    def test_c08_ui_show_info_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showInfoText(String, String)', ledger['N2933']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2933']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_info_text_state', ledger['N2933']['godot_owner'])
        self.assertIn('/root/C08UIShowInfoTextProof', ledger['N2933']['runtime_proof'])
        for name in ['test_c08_ui_show_info_text_registration', 'test_all_c08_ui_show_info_text_input_evidence_is_exact', 'test_ui_show_info_text_state', 'test_reference_graph_and_actual_c08_ui_show_info_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2933']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_info_text_state'))
        self.assertTrue(ledger['N2933']['deferred_exprs'])

    def test_all_c08_ui_show_info_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_info_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2933']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2933']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_info_text_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_info_text_state(', state)
        self.assertLess(state.index('static func source_ui_show_text_align_state('), state.index('static func source_ui_show_info_text_state('))
        self.assertLess(state.index('static func source_ui_show_info_text_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_info_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowInfoTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_INFO_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
