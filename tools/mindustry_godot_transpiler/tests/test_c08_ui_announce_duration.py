import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIAnnounceDurationProof.gd'

PROOF_KEYS = ['setup_ops_act_before_add_last_overwrites_old', 'act_update_positions_center_to_front', 'menu_short_circuits_hud_remove_attempted_then_added', 'hud_hidden_remove_attempted_before_add', 'hud_null_npe_during_act_never_added', 'short_duration_fade_and_remove_action_before_add', 'null_text_and_bundle_label_resolution', 'event_update_removes_when_menu_or_hud_hidden']

EXPECTED_EXPRS = ['    public void announce(String text, float duration){', '        Table t = new Table(Styles.black3);', '        t.touchable = Touchable.disabled;', '        t.margin(8f).add(text).style(Styles.outlineLabel).labelAlign(Align.center);', '        t.update(() -> {', '            t.setPosition(Core.graphics.getWidth()/2f, Core.graphics.getHeight()/2f, Align.center);', '            t.toFront();', '            if(state.isMenu() || !ui.hudfrag.shown){', '                t.remove();', '        t.actions(Actions.fadeOut(duration, Interp.pow4In), Actions.remove());', '        t.pack();', '        t.act(0.1f);', '        Core.scene.add(t);', '        lastAnnouncement = t;']

INPUT_SYMBOLS = ['source_ui_announce_duration_state_input.text', 'source_ui_announce_duration_state_input.duration', 'source_ui_announce_duration_state_input.bundle_texts', 'source_ui_announce_duration_state_input.width', 'source_ui_announce_duration_state_input.height', 'source_ui_announce_duration_state_input.is_menu', 'source_ui_announce_duration_state_input.hud_shown', 'source_ui_announce_duration_state_input.last_announcement', 'source_ui_announce_duration_state_input.event', 'source_ui_announce_duration_state_result.ops', 'source_ui_announce_duration_state_result.table', 'source_ui_announce_duration_state_result.text_display', 'source_ui_announce_duration_state_result.duration', 'source_ui_announce_duration_state_result.alpha_after_act', 'source_ui_announce_duration_state_result.fade_complete_before_add', 'source_ui_announce_duration_state_result.remove_action_ran_before_add', 'source_ui_announce_duration_state_result.update_ran_during_act', 'source_ui_announce_duration_state_result.position', 'source_ui_announce_duration_state_result.hud_read_during_act', 'source_ui_announce_duration_state_result.remove_attempted_before_add', 'source_ui_announce_duration_state_result.added_to_scene', 'source_ui_announce_duration_state_result.last_announcement', 'source_ui_announce_duration_state_result.previous_last_announcement', 'source_ui_announce_duration_state_result.old_announcement_removed', 'source_ui_announce_duration_state_result.thrown_error', 'source_ui_announce_duration_state_result.thrown_stage', 'source_ui_announce_duration_state_result.removed', 'source_ui_announce_duration_state_result.hud_read']


class C08UIAnnounceDurationTests(unittest.TestCase):
    def test_c08_ui_announce_duration_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.announce(String,float)', ledger['N2913']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2913']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_announce_duration_state', ledger['N2913']['godot_owner'])
        self.assertIn('/root/C08UIAnnounceDurationProof', ledger['N2913']['runtime_proof'])
        for name in ['test_c08_ui_announce_duration_registration', 'test_all_c08_ui_announce_duration_input_evidence_is_exact', 'test_ui_announce_duration_state', 'test_reference_graph_and_actual_c08_ui_announce_duration']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2913']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_announce_duration_state'))
        self.assertTrue(ledger['N2913']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2913']['deferred_exprs']))

    def test_all_c08_ui_announce_duration_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_announce_duration_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2913']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_announce_duration_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_announce_duration_state(', state)
        self.assertLess(state.index('static func source_ui_has_announcement_state('), state.index('static func source_ui_announce_duration_state('))
        self.assertLess(state.index('static func source_ui_announce_duration_state('), state.index('static func source_ui_format_icons_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_announce_duration(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIAnnounceDurationProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_ANNOUNCE_DURATION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
