import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FilterOptionSliderBuildProof.gd'

PROOF_KEYS = ['slider_build_label_branch', 'slider_build_table_branch', 'slider_build_getter_count', 'slider_build_slider_ops', 'slider_build_changed_branch', 'slider_build_released_branch', 'slider_build_stack_op', 'slider_build_keys']

EXPECTED_EXPRS = ['        @Override', '        public void build(Table table){', '            Element base;', '            if(!display){', '                Label l = new Label("@filter.option." + name);', '                l.setWrap(true);', '                l.setStyle(Styles.outlineLabel);', '                base = l;', '            }else{', '                Table t = new Table().marginLeft(11f).marginRight(11f);', '                base = t;', '                t.add("@filter.option." + name).growX().wrap().style(Styles.outlineLabel);', '                t.label(() -> Strings.autoFixed(getter.get(), 2)).style(Styles.outlineLabel).right().labelAlign(Align.right).padLeft(6);', '            }', '            base.touchable = Touchable.disabled;', '            Slider slider = new Slider(min, max, step, false);', '            slider.moved(setter);', '            slider.setValue(getter.get());', '            if(updateEditorOnChange){', '                slider.changed(changed);', '            }else{', '                slider.released(changed);', '            }', '            table.stack(slider, base).colspan(2).pad(3).growX().row();', '        }']

INPUT_SYMBOLS = ['source_filter_option_slider_build_state_input.name', 'source_filter_option_slider_build_state_input.display', 'source_filter_option_slider_build_state_input.getter_value', 'source_filter_option_slider_build_state_input.min_value', 'source_filter_option_slider_build_state_input.max_value', 'source_filter_option_slider_build_state_input.step', 'source_filter_option_slider_build_state_input.update_editor_on_change', 'source_filter_option_slider_build_state_result.ops', 'source_filter_option_slider_build_state_result.base_kind', 'source_filter_option_slider_build_state_result.getter_evaluations']


class C08FilterOptionSliderBuildTests(unittest.TestCase):
    def test_c08_filter_option_slider_build_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FilterOption.SliderOption.build(Table)', ledger['N2828']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2828']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_filter_option_slider_build_state', ledger['N2828']['godot_owner'])
        self.assertIn('/root/C08FilterOptionSliderBuildProof', ledger['N2828']['runtime_proof'])
        for name in ['test_c08_filter_option_slider_build_registration', 'test_all_c08_filter_option_slider_build_input_evidence_is_exact', 'test_filter_option_slider_build_state', 'test_reference_graph_and_actual_c08_filter_option_slider_build']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2828']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_filter_option_slider_build_state'))
        self.assertTrue(ledger['N2828']['deferred_exprs'])

    def test_all_c08_filter_option_slider_build_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_filter_option_slider_build_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/FilterOption.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2828']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_filter_option_slider_build_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_filter_option_slider_build_state(name: String, display: bool, getter_value: float, min_value: float, max_value: float, step: float, update_editor_on_change: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_filter_option_slider_display_state("),
            state.index("static func source_filter_option_slider_build_state("),
        )
        self.assertLess(
            state.index("static func source_filter_option_slider_build_state("),
            state.index("static func source_filter_option_toggle_build_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_filter_option_slider_build(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FilterOptionSliderBuildProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILTER_OPTION_SLIDER_BUILD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
