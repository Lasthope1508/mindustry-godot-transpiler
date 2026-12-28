import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIUpdateProof.gd'

PROOF_KEYS = ['disable_ui_returns_early_scene_unread', 'scene_null_returns_early_no_ops', 'full_order_no_tap_short_circuits_has_field', 'tap_no_field_keeps_focus', 'tap_hover_element_clears_focus', 'tap_hover_text_field_keeps_null_clears', 'begin_act_draw_throw_skips_end', 'hover_focus_end_throw_asymmetry']

EXPECTED_EXPRS = ['        if(disableUI || Core.scene == null) return;', '        PerfCounter.ui.begin();', '        Events.fire(Trigger.uiDrawBegin);', '        Core.scene.act();', '        Core.scene.draw();', '        if(Core.input.keyTap(KeyCode.mouseLeft) && Core.scene.hasField()){', '            Element e = Core.scene.getHoverElement();', '            if(!(e instanceof TextField)){', '                Core.scene.setKeyboardFocus(null);', '        Events.fire(Trigger.uiDrawEnd);', '        PerfCounter.ui.end();']

DEFERRED_EXPRS = ['    @Override', '    public void update(){', '    }']

INPUT_SYMBOLS = ['source_ui_update_state_input.disable_ui', 'source_ui_update_state_input.scene_present', 'source_ui_update_state_input.ui_draw_begin_throws', 'source_ui_update_state_input.scene_act_throws', 'source_ui_update_state_input.scene_draw_throws', 'source_ui_update_state_input.key_tap', 'source_ui_update_state_input.has_field', 'source_ui_update_state_input.hover_kind', 'source_ui_update_state_input.get_hover_throws', 'source_ui_update_state_input.set_keyboard_focus_throws', 'source_ui_update_state_input.ui_draw_end_throws', 'source_ui_update_state_result.ops', 'source_ui_update_state_result.disable_ui', 'source_ui_update_state_result.scene_present', 'source_ui_update_state_result.scene_read', 'source_ui_update_state_result.returned_early', 'source_ui_update_state_result.perf_began', 'source_ui_update_state_result.ui_draw_begin_fired', 'source_ui_update_state_result.scene_act_called', 'source_ui_update_state_result.scene_draw_called', 'source_ui_update_state_result.key_tap_read', 'source_ui_update_state_result.key_tap', 'source_ui_update_state_result.has_field_read', 'source_ui_update_state_result.has_field', 'source_ui_update_state_result.hover_read', 'source_ui_update_state_result.hover_kind', 'source_ui_update_state_result.keyboard_focus_cleared', 'source_ui_update_state_result.ui_draw_end_fired', 'source_ui_update_state_result.perf_ended', 'source_ui_update_state_result.thrown_error', 'source_ui_update_state_result.thrown_stage']


class C08UIUpdateTests(unittest.TestCase):
    def test_c08_ui_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.update()', ledger['N2942']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2942']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_update_state', ledger['N2942']['godot_owner'])
        self.assertIn('/root/C08UIUpdateProof', ledger['N2942']['runtime_proof'])
        for name in ['test_c08_ui_update_registration', 'test_all_c08_ui_update_input_evidence_is_exact', 'test_ui_update_state', 'test_reference_graph_and_actual_c08_ui_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2942']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_update_state'))
        self.assertTrue(ledger['N2942']['deferred_exprs'])

    def test_all_c08_ui_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2942']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2942']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_update_state(', state)
        self.assertLess(state.index('static func source_ui_get_dependencies_state('), state.index('static func source_ui_update_state('))
        self.assertLess(state.index('static func source_ui_update_state('), state.index('static func source_ui_update_margins_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
