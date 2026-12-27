import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIHideFollowUpMenuProof.gd'

PROOF_KEYS = ['absent_noop_map_unchanged', 'present_remove_before_hide', 'null_value_npe_after_remove', 'hide_throw_entry_already_gone', 'other_entries_kept_input_not_mutated', 'negative_and_zero_menu_ids', 'hide_called_once_with_value', 'ops_order_contains_remove_hide']

EXPECTED_EXPRS = ['    public void hideFollowUpMenu(int menuId) {', '        if(!followUpMenus.containsKey(menuId)) return;', '        followUpMenus.remove(menuId).hide();']

INPUT_SYMBOLS = ['source_ui_hide_follow_up_menu_state_input.menu_id', 'source_ui_hide_follow_up_menu_state_input.follow_up_menus', 'source_ui_hide_follow_up_menu_state_input.hide_throws', 'source_ui_hide_follow_up_menu_state_result.ops', 'source_ui_hide_follow_up_menu_state_result.menus', 'source_ui_hide_follow_up_menu_state_result.present', 'source_ui_hide_follow_up_menu_state_result.removed', 'source_ui_hide_follow_up_menu_state_result.hide_called', 'source_ui_hide_follow_up_menu_state_result.hidden', 'source_ui_hide_follow_up_menu_state_result.thrown_error', 'source_ui_hide_follow_up_menu_state_result.thrown_stage']


class C08UIHideFollowUpMenuTests(unittest.TestCase):
    def test_c08_ui_hide_follow_up_menu_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.hideFollowUpMenu(int)', ledger['N2913']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2913']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_hide_follow_up_menu_state', ledger['N2913']['godot_owner'])
        self.assertIn('/root/C08UIHideFollowUpMenuProof', ledger['N2913']['runtime_proof'])
        for name in ['test_c08_ui_hide_follow_up_menu_registration', 'test_all_c08_ui_hide_follow_up_menu_input_evidence_is_exact', 'test_ui_hide_follow_up_menu_state', 'test_reference_graph_and_actual_c08_ui_hide_follow_up_menu']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2913']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_hide_follow_up_menu_state'))
        self.assertTrue(ledger['N2913']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2913']['deferred_exprs']))

    def test_all_c08_ui_hide_follow_up_menu_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_hide_follow_up_menu_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2913']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_hide_follow_up_menu_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_hide_follow_up_menu_state(', state)
        self.assertLess(state.index('static func source_ui_announce_duration_state('), state.index('static func source_ui_hide_follow_up_menu_state('))
        self.assertLess(state.index('static func source_ui_hide_follow_up_menu_state('), state.index('static func source_ui_format_icons_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_hide_follow_up_menu(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIHideFollowUpMenuProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_HIDE_FOLLOW_UP_MENU_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
