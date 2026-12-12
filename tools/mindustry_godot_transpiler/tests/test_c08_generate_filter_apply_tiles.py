import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateFilterApplyTilesProof.gd'

PROOF_KEYS = ['apply_tiles_buffered_pack', 'apply_tiles_buffered_air_overlay', 'apply_tiles_buffered_block_set', 'apply_tiles_buffered_synthetic_guard', 'apply_tiles_buffered_packed_kept', 'apply_tiles_buffered_short_wrap', 'apply_tiles_unbuffered_packed_set', 'apply_tiles_unbuffered_floor_block']

EXPECTED_EXPRS = ['    public void apply(Tiles tiles, GenerateInput in){', '            long[] buffer = new long[tiles.width * tiles.height];', '                buffer[i] = PackTile.get(in.block.id, in.floor.id, in.overlay.id);', '                Block block = Vars.content.block(PackTile.block(b)), floorb = Vars.content.block(PackTile.floor(b)), overlay = Vars.content.block(PackTile.overlay(b));', '                if(floorb instanceof Floor floor){', '                    tile.setOverlay(!floor.hasSurface() && overlay.asFloor().needsSurface && overlay instanceof OreBlock ? Blocks.air : overlay);', '                if(!tile.block().synthetic() && !block.synthetic()){', '                if(in.floor instanceof Floor floor){', '                    tile.setOverlay(!floor.hasSurface() && in.overlay.asFloor().needsSurface && in.overlay instanceof OreBlock ? Blocks.air : in.overlay);', '                if(!tile.block().synthetic() && !in.block.synthetic()){', '                tile.setPackedData(in.packedData);']

INPUT_SYMBOLS = ['source_generate_filter_apply_tiles_input.buffered', 'source_generate_filter_apply_tiles_input.width', 'source_generate_filter_apply_tiles_input.height', 'source_generate_filter_apply_tiles_input.tiles', 'source_generate_filter_apply_tiles_input.apply_results', 'source_generate_filter_apply_tiles_input.content', 'source_generate_filter_apply_tiles_input.air_name', 'source_generate_filter_apply_tiles_result.tiles', 'source_generate_filter_apply_tiles_result.buffer']


class C08GenerateFilterApplyTilesTests(unittest.TestCase):
    def test_c08_generate_filter_apply_tiles_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GenerateFilter.apply(Tiles, GenerateInput)', ledger['N2728']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2728']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_generate_filter_apply_tiles_state', ledger['N2728']['godot_owner'])
        self.assertIn('/root/C08GenerateFilterApplyTilesProof', ledger['N2728']['runtime_proof'])
        for name in ['test_c08_generate_filter_apply_tiles_registration', 'test_all_c08_generate_filter_apply_tiles_input_evidence_is_exact', 'test_generate_filter_apply_tiles_state', 'test_reference_graph_and_actual_c08_generate_filter_apply_tiles']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2728']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_apply_tiles_state'))
        self.assertTrue(ledger['N2728']['deferred_exprs'])

    def test_all_c08_generate_filter_apply_tiles_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_apply_tiles_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2728']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_filter_apply_tiles_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_generate_filter_apply_tiles_state('), state_text.index('static func source_generate_filter_simple_name_state('))
        self.assertIn('static func source_generate_filter_apply_tiles_state(buffered: bool, width: int, height: int, tiles: Array, apply_results: Array, content: Dictionary, air_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_filter_apply_tiles(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateFilterApplyTilesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_FILTER_APPLY_TILES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
