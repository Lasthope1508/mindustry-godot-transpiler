import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIUpdateMarginsProof.gd'

PROOF_KEYS = ['portrait_padding_top_bottom_and_reset', 'landscape_square_padding_left_right', 'negative_padding_truncates_toward_zero', 'short_insets_partial_assign_then_bounds', 'null_insets_after_custom_padding', 'insets_throw_before_settings', 'settings_throw_margins_unchanged', 'extra_insets_ignored_and_input_not_mutated']

EXPECTED_EXPRS = ['    public void updateMargins(){', '        int[] insets = Core.graphics.getSafeInsets();', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', '        Core.scene.marginLeft = insets[0];', '        Core.scene.marginRight = insets[1];', '        Core.scene.marginTop = insets[2];', '        Core.scene.marginBottom = insets[3];', '        if(Core.graphics.getHeight() > Core.graphics.getWidth()){', '            Core.scene.marginTop += customPadding;', '            Core.scene.marginBottom += customPadding;', '            Core.scene.marginLeft += customPadding;', '            Core.scene.marginRight += customPadding;']

INPUT_SYMBOLS = ['source_ui_update_margins_state_input.insets', 'source_ui_update_margins_state_input.insets_throws', 'source_ui_update_margins_state_input.edge_padding', 'source_ui_update_margins_state_input.scl_factor', 'source_ui_update_margins_state_input.settings_throws', 'source_ui_update_margins_state_input.width', 'source_ui_update_margins_state_input.height', 'source_ui_update_margins_state_input.margins', 'source_ui_update_margins_state_result.ops', 'source_ui_update_margins_state_result.margins', 'source_ui_update_margins_state_result.custom_padding', 'source_ui_update_margins_state_result.portrait', 'source_ui_update_margins_state_result.thrown_error', 'source_ui_update_margins_state_result.thrown_stage', 'source_ui_update_margins_state_result.insets_read', 'source_ui_update_margins_state_result.settings_read']


class C08UIUpdateMarginsTests(unittest.TestCase):
    def test_c08_ui_update_margins_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.updateMargins()', ledger['N2913']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2913']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_update_margins_state', ledger['N2913']['godot_owner'])
        self.assertIn('/root/C08UIUpdateMarginsProof', ledger['N2913']['runtime_proof'])
        for name in ['test_c08_ui_update_margins_registration', 'test_all_c08_ui_update_margins_input_evidence_is_exact', 'test_ui_update_margins_state', 'test_reference_graph_and_actual_c08_ui_update_margins']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2913']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_update_margins_state'))
        self.assertTrue(ledger['N2913']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2913']['deferred_exprs']))

    def test_all_c08_ui_update_margins_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_update_margins_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2913']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_update_margins_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_update_margins_state(', state)
        self.assertLess(state.index('static func source_ui_get_dependencies_state('), state.index('static func source_ui_update_margins_state('))
        self.assertLess(state.index('static func source_ui_update_margins_state('), state.index('static func source_ui_get_icon_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_update_margins(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIUpdateMarginsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_UPDATE_MARGINS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
