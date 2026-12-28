import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIResizeProof.gd'

PROOF_KEYS = ['scene_null_returns_early_no_callee_no_event', 'ops_order_margins_then_scene_resize_then_event', 'portrait_margins_top_bottom_padding', 'width_height_verbatim_negative_zero', 'update_margins_throw_stops_resize_and_event', 'settings_throw_and_short_insets_partial_margins', 'scene_resize_throw_event_not_fired', 'event_listener_throw_after_resize_event_fired']

EXPECTED_EXPRS = ['    public void resize(int width, int height){', '        if(Core.scene == null) return;', '        updateMargins();', '        Core.scene.resize(width, height);', '        Events.fire(new ResizeEvent());']

DEFERRED_EXPRS = ['    @Override', '    }']

INPUT_SYMBOLS = ['source_ui_resize_state_input.scene_present', 'source_ui_resize_state_input.width', 'source_ui_resize_state_input.height', 'source_ui_resize_state_input.insets', 'source_ui_resize_state_input.insets_throws', 'source_ui_resize_state_input.edge_padding', 'source_ui_resize_state_input.scl_factor', 'source_ui_resize_state_input.settings_throws', 'source_ui_resize_state_input.graphics_width', 'source_ui_resize_state_input.graphics_height', 'source_ui_resize_state_input.margins', 'source_ui_resize_state_input.scene_resize_throws', 'source_ui_resize_state_input.event_listener_throws', 'source_ui_resize_state_result.ops', 'source_ui_resize_state_result.scene_present', 'source_ui_resize_state_result.width', 'source_ui_resize_state_result.height', 'source_ui_resize_state_result.returned_early', 'source_ui_resize_state_result.update_margins_called', 'source_ui_resize_state_result.margins', 'source_ui_resize_state_result.custom_padding', 'source_ui_resize_state_result.portrait', 'source_ui_resize_state_result.scene_resize_called', 'source_ui_resize_state_result.resize_width', 'source_ui_resize_state_result.resize_height', 'source_ui_resize_state_result.event_fired', 'source_ui_resize_state_result.event_type', 'source_ui_resize_state_result.thrown_error', 'source_ui_resize_state_result.thrown_stage']


class C08UIResizeTests(unittest.TestCase):
    def test_c08_ui_resize_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.resize(int, int)', ledger['N2941']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2941']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_resize_state', ledger['N2941']['godot_owner'])
        self.assertIn('/root/C08UIResizeProof', ledger['N2941']['runtime_proof'])
        for name in ['test_c08_ui_resize_registration', 'test_all_c08_ui_resize_input_evidence_is_exact', 'test_ui_resize_state', 'test_reference_graph_and_actual_c08_ui_resize']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2941']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_resize_state'))
        self.assertTrue(ledger['N2941']['deferred_exprs'])

    def test_all_c08_ui_resize_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_resize_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2941']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2941']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_resize_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_resize_state(', state)
        self.assertLess(state.index('static func source_ui_update_margins_state('), state.index('static func source_ui_resize_state('))
        self.assertLess(state.index('static func source_ui_resize_state('), state.index('static func source_ui_get_icon_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_resize(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIResizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_RESIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
