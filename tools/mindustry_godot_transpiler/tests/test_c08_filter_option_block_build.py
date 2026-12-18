import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FilterOptionBlockBuildProof.gd'

PROOF_KEYS = ['block_build_button_op', 'block_build_air_update', 'block_build_grid_filter', 'block_build_grid_air', 'block_build_row_break', 'block_build_fill_parent', 'block_build_clipboard', 'block_build_label_last']

EXPECTED_EXPRS = ['        @Override', '        public void build(Table table){', '            Button button = table.button(b -> b.image(supplier.get().uiIcon).update(i -> ((TextureRegionDrawable)i.getDrawable())', '                .setRegion(supplier.get() == Blocks.air ? Icon.none.getRegion() : supplier.get().uiIcon)).size(iconSmall), () -> {', '                BaseDialog dialog = new BaseDialog("@filter.option." + name);', '                dialog.cont.pane(t -> {', '                    int i = 0;', '                    for(Block block : content.blocks()){', '                        if(!filter.get(block)) continue;', '                        t.image(block == Blocks.air ? Icon.none.getRegion() : block.uiIcon).size(iconMed).pad(3).tooltip(block == Blocks.air ? "@none" : block.localizedName).get().clicked(() -> {', '                            consumer.get(block);', '                            dialog.hide();', '                            changed.run();', '                        });', '                        if(++i % 10 == 0) t.row();', '                    }', '                    dialog.setFillParent(i > 100);', '                }).scrollX(false);', '                dialog.addCloseButton();', '                dialog.show();', '            }).pad(4).margin(12f).get();', '            button.clicked(KeyCode.mouseMiddle, () -> {', '                Core.app.setClipboardText(supplier.get().name);', '                ui.showInfoFade("@copied");', '            });', '            button.clicked(KeyCode.mouseRight, () -> {', '                if(content.block(Core.app.getClipboardText()) != null && filter.get(content.block(Core.app.getClipboardText()))){', '                    consumer.get(content.block(Core.app.getClipboardText()));', '                    changed.run();', '                }', '            });', '            table.add("@filter.option." + name);', '        }']

INPUT_SYMBOLS = ['source_filter_option_block_build_state_input.name', 'source_filter_option_block_build_state_input.supplier_name', 'source_filter_option_block_build_state_input.supplier_is_air', 'source_filter_option_block_build_state_input.supplier_ui_icon', 'source_filter_option_block_build_state_input.blocks', 'source_filter_option_block_build_state_input.clipboard_block', 'source_filter_option_block_build_state_input.clipboard_filter_pass', 'source_filter_option_block_build_state_result.ops', 'source_filter_option_block_build_state_result.dialog_ops', 'source_filter_option_block_build_state_result.dialog_grid', 'source_filter_option_block_build_state_result.filtered_count', 'source_filter_option_block_build_state_result.fill_parent', 'source_filter_option_block_build_state_result.supplier_update_evaluations', 'source_filter_option_block_build_state_result.middle_click_ops', 'source_filter_option_block_build_state_result.right_click_ops', 'source_filter_option_block_build_state_result.clipboard_lookups']


class C08FilterOptionBlockBuildTests(unittest.TestCase):
    def test_c08_filter_option_block_build_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FilterOption.BlockOption.build(Table)', ledger['N2850']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2850']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_filter_option_block_build_state', ledger['N2850']['godot_owner'])
        self.assertIn('/root/C08FilterOptionBlockBuildProof', ledger['N2850']['runtime_proof'])
        for name in ['test_c08_filter_option_block_build_registration', 'test_all_c08_filter_option_block_build_input_evidence_is_exact', 'test_filter_option_block_build_state', 'test_reference_graph_and_actual_c08_filter_option_block_build']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2850']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_filter_option_block_build_state'))
        self.assertTrue(ledger['N2850']['deferred_exprs'])

    def test_all_c08_filter_option_block_build_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_filter_option_block_build_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/FilterOption.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2850']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_filter_option_block_build_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_filter_option_block_build_state(name: String, supplier_name: String, supplier_is_air: bool, supplier_ui_icon: String, blocks: Array, clipboard_block: Variant, clipboard_filter_pass: bool) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_filter_option_slider_build_state('),
            state.index('static func source_filter_option_block_build_state(name: Str'),
        )
        self.assertLess(
            state.index('static func source_filter_option_block_build_state(name: Str'),
            state.index('static func source_filter_option_toggle_build_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_filter_option_block_build(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FilterOptionBlockBuildProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILTER_OPTION_BLOCK_BUILD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
