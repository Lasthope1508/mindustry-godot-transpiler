import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CellLiquidDrawPuddleProof.gd'

PROOF_KEYS = ['super_first_then_cells', 'base_layer_block_over', 'base_layer_debris', 'build_present_over', 'tile_null_super_explodes', 'rand_sequence_cells', 'cells_zero_reset_no_z', 'negative_id_mod']

EXPECTED_EXPRS = ['    public void drawPuddle(Puddle puddle){', '        super.drawPuddle(puddle);', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', '        int id = puddle.id;', '        float length = Math.max(f, 0.3f) * 9f;', '        for(int i = 0; i < cells; i++){', '            Draw.z(baseLayer + i/1000f + (id % 100) / 10000f);', '            Draw.color(colorFrom, colorTo, rand.random(1f));', '            f * 3.8f * rand.random(0.35f, 1f) * Mathf.absin(Time.time + ((i + id) % 60) * 54, 75f * rand.random(1f, 2f), 1f));']

INPUT_SYMBOLS = ['source_cell_liquid_draw_puddle_state_input.puddle_null', 'source_cell_liquid_draw_puddle_state_input.amount', 'source_cell_liquid_draw_puddle_state_input.x', 'source_cell_liquid_draw_puddle_state_input.y', 'source_cell_liquid_draw_puddle_state_input.puddle_id', 'source_cell_liquid_draw_puddle_state_input.content_id', 'source_cell_liquid_draw_puddle_state_input.color', 'source_cell_liquid_draw_puddle_state_input.light_color', 'source_cell_liquid_draw_puddle_state_input.tile_null', 'source_cell_liquid_draw_puddle_state_input.floor_null', 'source_cell_liquid_draw_puddle_state_input.floor_is_liquid', 'source_cell_liquid_draw_puddle_state_input.block_null', 'source_cell_liquid_draw_puddle_state_input.block_solid', 'source_cell_liquid_draw_puddle_state_input.build_present', 'source_cell_liquid_draw_puddle_state_input.cells', 'source_cell_liquid_draw_puddle_state_input.color_from', 'source_cell_liquid_draw_puddle_state_input.color_to', 'source_cell_liquid_draw_puddle_state_input.time', 'source_cell_liquid_draw_puddle_state_input.throw_at', 'source_cell_liquid_draw_puddle_state_result.ops', 'source_cell_liquid_draw_puddle_state_result.base_layer', 'source_cell_liquid_draw_puddle_state_result.f', 'source_cell_liquid_draw_puddle_state_result.smag', 'source_cell_liquid_draw_puddle_state_result.thrown_error', 'source_cell_liquid_draw_puddle_state_result.thrown_stage']


class C08CellLiquidDrawPuddleTests(unittest.TestCase):
    def test_c08_cell_liquid_draw_puddle_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CellLiquid.drawPuddle(Puddle)', ledger['N2952']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2952']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_cell_liquid_draw_puddle_state', ledger['N2952']['godot_owner'])
        self.assertIn('/root/C08CellLiquidDrawPuddleProof', ledger['N2952']['runtime_proof'])
        for name in ['test_c08_cell_liquid_draw_puddle_registration', 'test_all_c08_cell_liquid_draw_puddle_input_evidence_is_exact', 'test_cell_liquid_draw_puddle_state', 'test_reference_graph_and_actual_c08_cell_liquid_draw_puddle']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2952']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_cell_liquid_draw_puddle_state'))
        self.assertTrue(ledger['N2952']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2952']['deferred_exprs']))

    def test_all_c08_cell_liquid_draw_puddle_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_cell_liquid_draw_puddle_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/CellLiquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2952']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_cell_liquid_draw_puddle_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_cell_liquid_draw_puddle_state(', state)
        self.assertLess(state.index('static func source_cell_liquid_react_state('), state.index('static func source_cell_liquid_draw_puddle_state('))
        self.assertLess(state.index('static func source_cell_liquid_draw_puddle_state('), state.index('static func source_item_set_stats_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_cell_liquid_draw_puddle(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CellLiquidDrawPuddleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CELL_LIQUID_DRAW_PUDDLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
