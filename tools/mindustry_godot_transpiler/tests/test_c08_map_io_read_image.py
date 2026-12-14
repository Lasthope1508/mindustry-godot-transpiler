import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOReadImageProof.gd'

PROOF_KEYS = ['read_image_building_skipped', 'read_image_overlay_branch', 'read_image_floor_branch', 'read_image_multiblock_branch', 'read_image_block_branch', 'read_image_y_flip_color', 'read_image_stone_default', 'read_image_visited_order']

EXPECTED_EXPRS = ['    public static void readImage(Pixmap pixmap, Tiles tiles){', '            int color = pixmap.get(tile.x, pixmap.height - 1 - tile.y);', '            Block block = ColorMapper.get(color);', '            if(block.hasBuilding()) continue;', '            if(block.isOverlay()){', '                tile.setOverlay(block.asFloor());', '            }else if(block.isFloor()){', '                tile.setFloor(block.asFloor());', '            }else if(block.isMultiblock()){', '                tile.setBlock(block, Team.derelict, 0);', '                tile.setBlock(block);', '            if(tile.floor() == Blocks.air){', '                tile.setFloor((Floor)Blocks.stone);', 'public class MapIO{']


class C08MapIoReadImageTests(unittest.TestCase):
    def test_c08_map_io_read_image_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.readImage(Pixmap, Tiles) is one of the two MapIO preview/readImage
        # methods of N2773 (research C8-37 SLOT-C3, Tier C,
        # canonical-only). Pixmap-frame confirmed by main
        # thread at numbering 2026-12-14 (B4 N2761 precedent).
        self.assertIn('MapIO.readImage(Pixmap, Tiles)', ledger['N2773']['java_method'])
        for symbol_name in ['source_map_io_read_image_state_input.width', 'source_map_io_read_image_state_input.height', 'source_map_io_read_image_state_input.pixels', 'source_map_io_read_image_state_input.tiles', 'source_map_io_read_image_state_input.block_by_color', 'source_map_io_read_image_state_result.ops', 'source_map_io_read_image_state_result.tiles', 'source_map_io_read_image_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2773']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_map_io_read_image_state', ledger['N2773']['godot_owner'])
        self.assertIn('/root/C08MapIOReadImageProof', ledger['N2773']['runtime_proof'])
        for name in ['test_c08_map_io_read_image_registration', 'test_all_c08_map_io_read_image_input_evidence_is_exact', 'test_map_io_read_image_state', 'test_reference_graph_and_actual_c08_map_io_read_image']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2773']['tests'])
        for symbol_name in ['source_map_io_read_image_state_input.width', 'source_map_io_read_image_state_input.height', 'source_map_io_read_image_state_input.pixels', 'source_map_io_read_image_state_input.tiles', 'source_map_io_read_image_state_input.block_by_color', 'source_map_io_read_image_state_result.ops', 'source_map_io_read_image_state_result.tiles', 'source_map_io_read_image_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_map_io_read_image_state'))
        self.assertTrue(ledger['N2773']['deferred_exprs'])

    def test_all_c08_map_io_read_image_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_read_image_state_input.width', 'source_map_io_read_image_state_input.height', 'source_map_io_read_image_state_input.pixels', 'source_map_io_read_image_state_input.tiles', 'source_map_io_read_image_state_input.block_by_color', 'source_map_io_read_image_state_result.ops', 'source_map_io_read_image_state_result.tiles', 'source_map_io_read_image_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_read_image_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2773']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_read_image_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (map_io_* stems live there, N2761 precedent;
        # draft said SourceMapState -- deviation), Java order.
        self.assertIn('static func source_map_io_read_image_state(width: int, height: int, pixels: Array, tiles: Array, block_by_color: Dictionary) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_write_image_state'), type_io_state.index('static func source_map_io_read_image_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_read_image(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOReadImageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_READ_IMAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
