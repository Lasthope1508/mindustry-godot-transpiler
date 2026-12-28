import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIShowFollowUpMenuProof.gd'

PROOF_KEYS = ['ops_order_old_replaced_show_before_old_hide_put', 'construction_throw_menus_untouched_old_kept', 'no_old_else_show_put_negative_id', 'old_null_value_else_branch_overwritten', 'button_callback_then_hide_only_not_in_game', 'button_callback_null_throw_state_null_stays_shown', 'escape_back_post_hide_remove_before_callback_minus1', 'show_throw_old_hide_throw_put_skipped_enter_noop']

EXPECTED_EXPRS = ['    public void showFollowUpMenu(int menuId, String title, String message, String[][] options, Intc callback) {', '            if(!state.isGame()){', '                myself.hide();', '        dialog.closeOnBack(() -> {', '            followUpMenus.remove(menuId);', '            callback.get(-1);', '        Dialog oldDialog = followUpMenus.remove(menuId);', '        if(oldDialog != null){', '            dialog.show(Core.scene, null);', '            oldDialog.hide(null);', '            dialog.show();', '        followUpMenus.put(menuId, dialog);']

DEFERRED_EXPRS = ['        Dialog dialog = newMenuDialog(title, message, options, (option, myself) -> {', '            callback.get(option);', '            }', '        });', '        }else{', '        }', '    }']

INPUT_SYMBOLS = ['source_ui_show_follow_up_menu_state_input.menu_id', 'source_ui_show_follow_up_menu_state_input.title', 'source_ui_show_follow_up_menu_state_input.message', 'source_ui_show_follow_up_menu_state_input.options', 'source_ui_show_follow_up_menu_state_input.bundle_texts', 'source_ui_show_follow_up_menu_state_input.follow_up_menus', 'source_ui_show_follow_up_menu_state_input.callback_present', 'source_ui_show_follow_up_menu_state_input.callback_throws', 'source_ui_show_follow_up_menu_state_input.state_present', 'source_ui_show_follow_up_menu_state_input.is_game', 'source_ui_show_follow_up_menu_state_input.event', 'source_ui_show_follow_up_menu_state_input.event_option', 'source_ui_show_follow_up_menu_state_input.show_throws', 'source_ui_show_follow_up_menu_state_input.old_hide_throws', 'source_ui_show_follow_up_menu_state_result.ops', 'source_ui_show_follow_up_menu_state_result.dialog', 'source_ui_show_follow_up_menu_state_result.title', 'source_ui_show_follow_up_menu_state_result.title_display', 'source_ui_show_follow_up_menu_state_result.message', 'source_ui_show_follow_up_menu_state_result.message_display', 'source_ui_show_follow_up_menu_state_result.buttons', 'source_ui_show_follow_up_menu_state_result.option_count', 'source_ui_show_follow_up_menu_state_result.bundle_lookups', 'source_ui_show_follow_up_menu_state_result.menus', 'source_ui_show_follow_up_menu_state_result.menu_id', 'source_ui_show_follow_up_menu_state_result.old_dialog', 'source_ui_show_follow_up_menu_state_result.old_present', 'source_ui_show_follow_up_menu_state_result.close_on_back_registered', 'source_ui_show_follow_up_menu_state_result.shown', 'source_ui_show_follow_up_menu_state_result.hidden', 'source_ui_show_follow_up_menu_state_result.hide_posted', 'source_ui_show_follow_up_menu_state_result.callback_called', 'source_ui_show_follow_up_menu_state_result.callback_option', 'source_ui_show_follow_up_menu_state_result.put_done', 'source_ui_show_follow_up_menu_state_result.thrown_error', 'source_ui_show_follow_up_menu_state_result.thrown_stage']


class C08UIShowFollowUpMenuTests(unittest.TestCase):
    def test_c08_ui_show_follow_up_menu_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.showFollowUpMenu(int, String, String, String[][], Intc)', ledger['N2940']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2940']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_show_follow_up_menu_state', ledger['N2940']['godot_owner'])
        self.assertIn('/root/C08UIShowFollowUpMenuProof', ledger['N2940']['runtime_proof'])
        for name in ['test_c08_ui_show_follow_up_menu_registration', 'test_all_c08_ui_show_follow_up_menu_input_evidence_is_exact', 'test_ui_show_follow_up_menu_state', 'test_reference_graph_and_actual_c08_ui_show_follow_up_menu']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2940']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_show_follow_up_menu_state'))
        self.assertTrue(ledger['N2940']['deferred_exprs'])

    def test_all_c08_ui_show_follow_up_menu_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_show_follow_up_menu_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2940']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2940']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_show_follow_up_menu_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_show_follow_up_menu_state(', state)
        self.assertLess(state.index('static func source_ui_show_menu_state('), state.index('static func source_ui_show_follow_up_menu_state('))
        self.assertLess(state.index('static func source_ui_show_follow_up_menu_state('), state.index('static func source_ui_hide_follow_up_menu_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_show_follow_up_menu(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIShowFollowUpMenuProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_SHOW_FOLLOW_UP_MENU_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
