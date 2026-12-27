import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIAddDescTooltipProof.gd'

PROOF_KEYS = ['null_description_early_return_elem_untouched', 'null_elem_tooltip_built_then_npe', 'listener_added_no_dedupe_count', 'tooltip_content_black8_margin_lightgray_bundle', 'container_alpha_scale_touchable_allow_mobile', 'set_container_position_ignores_xy_pack_first', 'set_container_position_null_element_npe', 'dollar_prefix_and_missing_key_raw_fallback']

EXPECTED_EXPRS = ['    public void addDescTooltip(Element elem, String description){', '        if(description == null) return;', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', '                allowMobile = true;', '            protected void setContainerPosition(Element element, float x, float y){', '                this.targetActor = element;', '                Vec2 pos = element.localToStageCoordinates(Tmp.v1.set(0, 0));', '                container.pack();', '                container.setPosition(pos.x, pos.y, Align.topLeft);', '                container.setOrigin(0, element.getHeight());']

INPUT_SYMBOLS = ['source_ui_add_desc_tooltip_state_input.elem', 'source_ui_add_desc_tooltip_state_input.description', 'source_ui_add_desc_tooltip_state_input.bundle_texts', 'source_ui_add_desc_tooltip_state_input.existing_listeners', 'source_ui_add_desc_tooltip_state_input.event', 'source_ui_add_desc_tooltip_state_input.event_element', 'source_ui_add_desc_tooltip_state_input.element_pos', 'source_ui_add_desc_tooltip_state_input.element_height', 'source_ui_add_desc_tooltip_state_input.event_x', 'source_ui_add_desc_tooltip_state_input.event_y', 'source_ui_add_desc_tooltip_state_result.ops', 'source_ui_add_desc_tooltip_state_result.returned_early', 'source_ui_add_desc_tooltip_state_result.tooltip', 'source_ui_add_desc_tooltip_state_result.listener_added', 'source_ui_add_desc_tooltip_state_result.listener_count', 'source_ui_add_desc_tooltip_state_result.thrown_error', 'source_ui_add_desc_tooltip_state_result.thrown_stage', 'source_ui_add_desc_tooltip_state_result.target_actor', 'source_ui_add_desc_tooltip_state_result.container_position', 'source_ui_add_desc_tooltip_state_result.container_origin', 'source_ui_add_desc_tooltip_state_result.packed_before_position']


class C08UIAddDescTooltipTests(unittest.TestCase):
    def test_c08_ui_add_desc_tooltip_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.addDescTooltip(Element,String)', ledger['N2913']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2913']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_add_desc_tooltip_state', ledger['N2913']['godot_owner'])
        self.assertIn('/root/C08UIAddDescTooltipProof', ledger['N2913']['runtime_proof'])
        for name in ['test_c08_ui_add_desc_tooltip_registration', 'test_all_c08_ui_add_desc_tooltip_input_evidence_is_exact', 'test_ui_add_desc_tooltip_state', 'test_reference_graph_and_actual_c08_ui_add_desc_tooltip']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2913']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_add_desc_tooltip_state'))
        self.assertTrue(ledger['N2913']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2913']['deferred_exprs']))

    def test_all_c08_ui_add_desc_tooltip_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_add_desc_tooltip_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2913']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_add_desc_tooltip_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_add_desc_tooltip_state(', state)
        self.assertLess(state.index('static func source_ui_show_text_input_state('), state.index('static func source_ui_add_desc_tooltip_state('))
        self.assertLess(state.index('static func source_ui_add_desc_tooltip_state('), state.index('static func source_ui_has_announcement_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_add_desc_tooltip(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIAddDescTooltipProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_ADD_DESC_TOOLTIP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
