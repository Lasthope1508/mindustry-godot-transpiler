import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherFixContentArraysProof.gd'

PROOF_KEYS = ['fix_noop_when_not_needed', 'fix_synthetic_blocks_only', 'fix_block_capacity_args', 'fix_editor_branch_ops', 'fix_liquids_uses_items_bug', 'fix_headless_skips_editor', 'fix_clears_needs_flag', 'fix_editor_short_circuit']

EXPECTED_EXPRS = ['public class DataPatcher{', '    public static void fixContentArrays(){', '        if(!needsArrayFix) return;', '        int items = Vars.content.items().size, liquids = Vars.content.liquids().size;', '', '        //block item/liquid filter', '        for(var block : Vars.content.blocks()){', "            //don't waste time resizing arrays for blocks that can't use them", '            if(!block.synthetic()) continue;', '', '            block.checkContentArrayCapacity(items, liquids);', '        }', '', '        //resize capacities in the world (editor). this SHOULD be the only time when fixing arrays is necessary', '        if(!Vars.headless && Vars.ui != null && Vars.ui.editor != null && Vars.ui.editor.isShown()){', '            int wh = Vars.world.width() * Vars.world.height();', '            for(int i = 0; i < wh; i++){', '                var b = Vars.world.tiles.geti(i).build;', '                if(b != null && b.items != null) b.items.checkArrayCapacity(items);', '                if(b != null && b.liquids != null) b.liquids.checkArrayCapacity(items);', '            }', '        }', '', "        //TODO: this doesn't do anything about extensive ItemSeq usage across the codebase, which is limited to the campaign", "        //TODO: this also doesn't change sectors", '        needsArrayFix = false;', '    }']

INPUT_SYMBOLS = ['source_data_patcher_fix_content_arrays_state_input.needs_array_fix', 'source_data_patcher_fix_content_arrays_state_input.items', 'source_data_patcher_fix_content_arrays_state_input.liquids', 'source_data_patcher_fix_content_arrays_state_input.blocks', 'source_data_patcher_fix_content_arrays_state_input.headless', 'source_data_patcher_fix_content_arrays_state_input.ui_present', 'source_data_patcher_fix_content_arrays_state_input.editor_present', 'source_data_patcher_fix_content_arrays_state_input.editor_shown', 'source_data_patcher_fix_content_arrays_state_input.world_width', 'source_data_patcher_fix_content_arrays_state_input.world_height', 'source_data_patcher_fix_content_arrays_state_input.tiles', 'source_data_patcher_fix_content_arrays_state_result.ops', 'source_data_patcher_fix_content_arrays_state_result.needs_array_fix', 'source_data_patcher_fix_content_arrays_state_result.editor_evaluated', 'source_data_patcher_fix_content_arrays_state_result.throws']


class C08DataPatcherFixContentArraysTests(unittest.TestCase):
    def test_c08_data_patcher_fix_content_arrays_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.fixContentArrays()', ledger['N2789']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2789']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_fix_content_arrays_state', ledger['N2789']['godot_owner'])
        self.assertIn('/root/C08DataPatcherFixContentArraysProof', ledger['N2789']['runtime_proof'])
        for name in ['test_c08_data_patcher_fix_content_arrays_registration', 'test_all_c08_data_patcher_fix_content_arrays_input_evidence_is_exact', 'test_data_patcher_fix_content_arrays_state', 'test_reference_graph_and_actual_c08_data_patcher_fix_content_arrays']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2789']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_fix_content_arrays_state'))
        self.assertTrue(ledger['N2789']['deferred_exprs'])

    def test_all_c08_data_patcher_fix_content_arrays_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_fix_content_arrays_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2789']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_fix_content_arrays_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_call_content_remove_state('), state_text.index('static func source_data_patcher_fix_content_arrays_state('))
        self.assertLess(state_text.index('static func source_data_patcher_fix_content_arrays_state('), state_text.index('static func source_data_patcher_visit_state('))
        self.assertIn('static func source_data_patcher_fix_content_arrays_state(needs_array_fix: bool, items: int, liquids: int, blocks: Array, headless: bool, ui_present: bool, editor_present: bool, editor_shown: bool, world_width: int, world_height: int, tiles: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_fix_content_arrays(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherFixContentArraysProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_FIX_CONTENT_ARRAYS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
