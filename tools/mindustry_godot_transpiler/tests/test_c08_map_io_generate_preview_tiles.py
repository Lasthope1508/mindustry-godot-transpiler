import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOGeneratePreviewTilesProof.gd'

PROOF_KEYS = ['preview_block_minimap_color', 'preview_floor_minimap_color', 'preview_synthetic_falls_to_color_for', 'preview_zero_minimap_falls_to_color_for', 'preview_overlay_blocks_floor_branch', 'preview_y_flip_rows', 'preview_visited_x_outer_order', 'preview_pixmap_descriptor_shape']

EXPECTED_EXPRS = ['    public static Pixmap generatePreview(Tiles tiles){', '        Pixmap pixmap = new Pixmap(tiles.width, tiles.height);', '                if(!tile.block().synthetic() && tile.block() != Blocks.air){', '                    color = tile.block().minimapColor(tile);', '                }else if(tile.overlay() == Blocks.air && tile.block() == Blocks.air){', '                    color = tile.floor().minimapColor(tile);', '                if(color == 0) color = colorFor(tile.block(), tile.floor(), tile.overlay(), tile.team());', '                pixmap.set(x, pixmap.height - 1 - y, color);', 'public class MapIO{']


class C08MapIoGeneratePreviewTilesTests(unittest.TestCase):
    def test_c08_map_io_generate_preview_tiles_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.generatePreview(Tiles) (MapIO.java:190-206) is one of
        # the six MapIO map/pixmap methods of N2761
        # (research C8-37 SLOT-B4, Tier B, canonical-only).
        # Frame: pixmap descriptor grid of int colors; minimapColor and colorFor results precomputed per tile (colorFor itself already ported N2655, not re-taken, its exact_exprs not quoted); GD applies the Java branch conditions verbatim, x-outer/y-inner loop, y-flip set(x, height-1-y).
        self.assertIn(
            'MapIO.generatePreview(Tiles)',
            ledger['N2761']['java_method'],
        )
        for symbol_name in ['source_map_io_generate_preview_tiles_state_input.width', 'source_map_io_generate_preview_tiles_state_input.height', 'source_map_io_generate_preview_tiles_state_input.tiles', 'source_map_io_generate_preview_tiles_state_result.pixmap', 'source_map_io_generate_preview_tiles_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2761']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_map_io_generate_preview_tiles_state',
            ledger['N2761']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapIOGeneratePreviewTilesProof',
            ledger['N2761']['runtime_proof'],
        )
        for name in ['test_c08_map_io_generate_preview_tiles_registration', 'test_all_c08_map_io_generate_preview_tiles_input_evidence_is_exact', 'test_map_io_generate_preview_tiles_state', 'test_reference_graph_and_actual_c08_map_io_generate_preview_tiles']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2761']['tests'])
        for symbol_name in ['source_map_io_generate_preview_tiles_state_input.width', 'source_map_io_generate_preview_tiles_state_input.height', 'source_map_io_generate_preview_tiles_state_input.tiles', 'source_map_io_generate_preview_tiles_state_result.pixmap', 'source_map_io_generate_preview_tiles_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_generate_preview_tiles_state'))
        self.assertTrue(ledger['N2761']['deferred_exprs'])

    def test_all_c08_map_io_generate_preview_tiles_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_generate_preview_tiles_state_input.width', 'source_map_io_generate_preview_tiles_state_input.height', 'source_map_io_generate_preview_tiles_state_input.tiles', 'source_map_io_generate_preview_tiles_state_result.pixmap', 'source_map_io_generate_preview_tiles_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_generate_preview_tiles_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2761']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_generate_preview_tiles_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (existing map_io_* stems live there), Java order
        # around isImage/colorFor.
        self.assertIn('static func source_map_io_generate_preview_tiles_state(width: int, height: int, tiles: Array) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_load_map_state'), type_io_state.index('static func source_map_io_generate_preview_tiles_state'))
        self.assertLess(type_io_state.index('static func source_map_io_generate_preview_tiles_state'), type_io_state.index('static func source_map_io_color_for_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_generate_preview_tiles(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOGeneratePreviewTilesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_GENERATE_PREVIEW_TILES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
