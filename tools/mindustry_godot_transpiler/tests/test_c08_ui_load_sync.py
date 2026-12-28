import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UILoadSyncProof.gd'

PROOF_KEYS = ['full_desktop_order_and_state', 'mobile_offset_accumulates_scl', 'early_throw_stages_keep_prior_ops', 'update_margins_callee_throw_after_scene', 'load_stage_throws_stop_later_loads', 'tooltips_and_cursor_throw_asymmetry', 'lambda_events_text_error_clicked', 'lambda_events_unregistered_never_fire']

EXPECTED_EXPRS = ['        Fonts.outline.getData().markupEnabled = true;', '        Fonts.def.getData().markupEnabled = true;', '        Fonts.def.setOwnsTexture(false);', '        Core.assets.getAll(Font.class, new Seq<>()).each(font -> font.setUseIntegerPositions(true));', '        Core.scene = new Scene();', '        Core.input.addProcessor(Core.scene);', '        Tex.load();', '        Icon.load();', '        Styles.load();', '        Tex.loadStyles();', '        Fonts.loadContentIcons();', '        Dialog.setShowAction(() -> sequence(alpha(0f), fadeIn(0.1f)));', '        Dialog.setHideAction(() -> sequence(fadeOut(0.1f)));', '        Tooltips.getInstance().animations = false;', '        Tooltips.getInstance().textProvider = text -> new Tooltip(t -> t.background(Styles.black8).margin(4f).add(text));', '            Tooltips.getInstance().offsetY += Scl.scl(60f);', '        Core.settings.setErrorHandler(e -> {', '            Core.app.post(() -> showErrorMessage("Failed to access local storage.\\nSettings will not be saved."));', '        ClickListener.clicked = () -> Sounds.uiButton.play();', '        drillCursor = Core.graphics.newCursor("drill", Fonts.cursorScale());', '        unloadCursor = Core.graphics.newCursor("unload", Fonts.cursorScale());', '        targetCursor = Core.graphics.newCursor("target", Fonts.cursorScale());', '        repairCursor = Core.graphics.newCursor("repair", Fonts.cursorScale());']

DEFERRED_EXPRS = ['    @Override', '    public void loadSync(){', '        updateMargins();', '        if(mobile){', '            Log.err(e);']

INPUT_SYMBOLS = ['source_ui_load_sync_state_input.mobile', 'source_ui_load_sync_state_input.font_count', 'source_ui_load_sync_state_input.outline_throws', 'source_ui_load_sync_state_input.def_throws', 'source_ui_load_sync_state_input.get_all_fonts_throws', 'source_ui_load_sync_state_input.add_processor_throws', 'source_ui_load_sync_state_input.insets', 'source_ui_load_sync_state_input.insets_throws', 'source_ui_load_sync_state_input.edge_padding', 'source_ui_load_sync_state_input.scl_factor', 'source_ui_load_sync_state_input.settings_throws', 'source_ui_load_sync_state_input.graphics_width', 'source_ui_load_sync_state_input.graphics_height', 'source_ui_load_sync_state_input.margins', 'source_ui_load_sync_state_input.load_throws_stage', 'source_ui_load_sync_state_input.tooltips_throws', 'source_ui_load_sync_state_input.initial_offset_y', 'source_ui_load_sync_state_input.cursor_throws_at', 'source_ui_load_sync_state_input.invoke_text_provider', 'source_ui_load_sync_state_input.tooltip_text', 'source_ui_load_sync_state_input.invoke_error_handler', 'source_ui_load_sync_state_input.invoke_clicked', 'source_ui_load_sync_state_result.ops', 'source_ui_load_sync_state_result.mobile', 'source_ui_load_sync_state_result.outline_markup_enabled', 'source_ui_load_sync_state_result.def_markup_enabled', 'source_ui_load_sync_state_result.def_owns_texture', 'source_ui_load_sync_state_result.fonts_integer_positions', 'source_ui_load_sync_state_result.scene_assigned', 'source_ui_load_sync_state_result.processor_added', 'source_ui_load_sync_state_result.update_margins_called', 'source_ui_load_sync_state_result.margins', 'source_ui_load_sync_state_result.custom_padding', 'source_ui_load_sync_state_result.portrait', 'source_ui_load_sync_state_result.loads_completed', 'source_ui_load_sync_state_result.show_action', 'source_ui_load_sync_state_result.hide_action', 'source_ui_load_sync_state_result.tooltips_animations', 'source_ui_load_sync_state_result.text_provider_registered', 'source_ui_load_sync_state_result.offset_y', 'source_ui_load_sync_state_result.error_handler_registered', 'source_ui_load_sync_state_result.clicked_registered', 'source_ui_load_sync_state_result.cursors', 'source_ui_load_sync_state_result.thrown_error', 'source_ui_load_sync_state_result.thrown_stage', 'source_ui_load_sync_state_result.callee_thrown_stage']


class C08UILoadSyncTests(unittest.TestCase):
    def test_c08_ui_load_sync_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.loadSync()', ledger['N2943']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2943']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_load_sync_state', ledger['N2943']['godot_owner'])
        self.assertIn('/root/C08UILoadSyncProof', ledger['N2943']['runtime_proof'])
        for name in ['test_c08_ui_load_sync_registration', 'test_all_c08_ui_load_sync_input_evidence_is_exact', 'test_ui_load_sync_state', 'test_reference_graph_and_actual_c08_ui_load_sync']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2943']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_load_sync_state'))
        self.assertTrue(ledger['N2943']['deferred_exprs'])

    def test_all_c08_ui_load_sync_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_load_sync_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2943']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2943']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_load_sync_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_load_sync_state(', state)
        self.assertLess(state.index('static func source_ui_load_colors_state('), state.index('static func source_ui_load_sync_state('))
        self.assertLess(state.index('static func source_ui_load_sync_state('), state.index('static func source_ui_get_dependencies_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_load_sync(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UILoadSyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_LOAD_SYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
