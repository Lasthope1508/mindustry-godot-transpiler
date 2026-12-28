import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowSmallProof.gd'

PROOF_KEYS = ['ops_order_margin10_title_image_before_show', 'title_null_illegal_argument_before_ops', 'title_bundle_resolves_raw_fallback', 'title_table_image_accent_height3_growx_pad2', 'text_null_empty_bundle_raw_fallback', 'ok_button_hides_synchronously', 'back_posts_hide_enter_does_not_close', 'show_throw_after_initializer_not_shown']

EXPECTED_EXPRS = ['    public void showSmall(String titleText, String text){', '            cont.margin(10).add(text);', '            titleTable.row();', '            titleTable.image().color(Pal.accent).height(3f).growX().pad(2f);']

DEFERRED_EXPRS = ['        new Dialog(titleText){{', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', '            closeOnBack();', '        }}.show();']

INPUT_SYMBOLS = ['source_ui_show_small_state_input.title_text', 'source_ui_show_small_state_input.text', 'source_ui_show_small_state_input.bundle_texts', 'source_ui_show_small_state_input.event', 'source_ui_show_small_state_input.show_throws', 'source_ui_show_small_state_result.ops', 'source_ui_show_small_state_result.dialog', 'source_ui_show_small_state_result.title', 'source_ui_show_small_state_result.title_display', 'source_ui_show_small_state_result.text_display', 'source_ui_show_small_state_result.ok_display', 'source_ui_show_small_state_result.cont_margin', 'source_ui_show_small_state_result.title_image_color', 'source_ui_show_small_state_result.title_image_height', 'source_ui_show_small_state_result.title_image_grow_x', 'source_ui_show_small_state_result.title_image_pad', 'source_ui_show_small_state_result.ok_size', 'source_ui_show_small_state_result.ok_pad', 'source_ui_show_small_state_result.shown', 'source_ui_show_small_state_result.hidden', 'source_ui_show_small_state_result.hide_posted', 'source_ui_show_small_state_result.enter_closes', 'source_ui_show_small_state_result.hidden_listener_registered', 'source_ui_show_small_state_result.fill_parent', 'source_ui_show_small_state_result.bundle_lookups', 'source_ui_show_small_state_result.thrown_error', 'source_ui_show_small_state_result.thrown_stage']


class C08UIShowSmallTests(unittest.TestCase):
    def test_c08_ui_show_small_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showSmall(String, String)', ledger['N2934']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2934']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_small_state', ledger['N2934']['godot_owner'])
        self.assertIn('/root/C08UIShowSmallProof', ledger['N2934']['runtime_proof'])
        for name in ['test_c08_ui_show_small_registration', 'test_all_c08_ui_show_small_input_evidence_is_exact', 'test_ui_show_small_state', 'test_reference_graph_and_actual_c08_ui_show_small']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2934']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_small_state'))
        self.assertTrue(ledger['N2934']['deferred_exprs'])

    def test_all_c08_ui_show_small_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_small_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2934']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2934']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_small_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_small_state(', state)
        self.assertLess(state.index('static func source_ui_show_info_text_state('), state.index('static func source_ui_show_small_state('))
        self.assertLess(state.index('static func source_ui_show_small_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_small(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowSmallProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_SMALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
