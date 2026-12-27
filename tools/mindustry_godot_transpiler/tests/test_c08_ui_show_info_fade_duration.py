import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowInfoFadeDurationProof.gd'

PROOF_KEYS = ['setup_ops_order_margin_applied_scene_add', 'cinfo_null_npe_after_table_setup', 'cinfo_hidden_short_circuits_menu_no_margin', 'menu_visible_no_margin_menu_read', 'margin_float32_division_unclamped', 'duration_forwarded_verbatim_negative_nan', 'null_info_and_bundle_label_resolution', 'no_last_announcement_no_update_registered']

EXPECTED_EXPRS = ['    public void showInfoFade(String info, float duration){', '        var cinfo = Core.scene.find("coreinfo");', '        Table table = new Table();', '        table.touchable = Touchable.disabled;', '        table.setFillParent(true);', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', '        table.actions(Actions.fadeOut(duration, Interp.fade), Actions.remove());', '        table.top().add(info).style(Styles.outlineLabel).padTop(10);', '        Core.scene.add(table);']

INPUT_SYMBOLS = ['source_ui_show_info_fade_duration_state_input.info', 'source_ui_show_info_fade_duration_state_input.duration', 'source_ui_show_info_fade_duration_state_input.bundle_texts', 'source_ui_show_info_fade_duration_state_input.cinfo', 'source_ui_show_info_fade_duration_state_input.scl_factor', 'source_ui_show_info_fade_duration_state_input.is_menu', 'source_ui_show_info_fade_duration_state_input.last_announcement', 'source_ui_show_info_fade_duration_state_result.ops', 'source_ui_show_info_fade_duration_state_result.table', 'source_ui_show_info_fade_duration_state_result.info_display', 'source_ui_show_info_fade_duration_state_result.duration', 'source_ui_show_info_fade_duration_state_result.margin_top', 'source_ui_show_info_fade_duration_state_result.margin_applied', 'source_ui_show_info_fade_duration_state_result.is_menu_read', 'source_ui_show_info_fade_duration_state_result.added_to_scene', 'source_ui_show_info_fade_duration_state_result.last_announcement', 'source_ui_show_info_fade_duration_state_result.last_announcement_assigned', 'source_ui_show_info_fade_duration_state_result.update_registered', 'source_ui_show_info_fade_duration_state_result.thrown_error', 'source_ui_show_info_fade_duration_state_result.thrown_stage']


class C08UIShowInfoFadeDurationTests(unittest.TestCase):
    def test_c08_ui_show_info_fade_duration_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showInfoFade(String,float)', ledger['N2926']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2926']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_info_fade_duration_state', ledger['N2926']['godot_owner'])
        self.assertIn('/root/C08UIShowInfoFadeDurationProof', ledger['N2926']['runtime_proof'])
        for name in ['test_c08_ui_show_info_fade_duration_registration', 'test_all_c08_ui_show_info_fade_duration_input_evidence_is_exact', 'test_ui_show_info_fade_duration_state', 'test_reference_graph_and_actual_c08_ui_show_info_fade_duration']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2926']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_info_fade_duration_state'))
        self.assertTrue(ledger['N2926']['deferred_exprs'])
        self.assertTrue(any('delegate' in d.lower() for d in ledger['N2926']['deferred_exprs']))

    def test_all_c08_ui_show_info_fade_duration_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_info_fade_duration_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2926']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_info_fade_duration_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_info_fade_duration_state(', state)
        self.assertLess(state.index('static func source_ui_show_text_input_state('), state.index('static func source_ui_show_info_fade_duration_state('))
        self.assertLess(state.index('static func source_ui_show_info_fade_duration_state('), state.index('static func source_ui_add_desc_tooltip_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_info_fade_duration(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowInfoFadeDurationProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_INFO_FADE_DURATION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
