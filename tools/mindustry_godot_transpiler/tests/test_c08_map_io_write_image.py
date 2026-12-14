import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOWriteImageProof.gd'

PROOF_KEYS = ['write_image_block_color_when_has_color', 'write_image_floor_when_no_color', 'write_image_floor_when_has_building', 'write_image_y_flip_rows', 'write_image_visited_iteration_order', 'write_image_pixmap_descriptor_shape', 'write_image_deterministic', 'write_image_stateless_across_calls']

EXPECTED_EXPRS = ['    public static Pixmap writeImage(Tiles tiles){', '        Pixmap pix = new Pixmap(tiles.width, tiles.height);', '            int color = tile.block().hasColor && !tile.block().hasBuilding() ? tile.block().mapColor.rgba() : tile.floor().mapColor.rgba();', '            pix.set(tile.x, tiles.height - 1 - tile.y, color);', 'public class MapIO{']


class C08MapIoWriteImageTests(unittest.TestCase):
    def test_c08_map_io_write_image_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.writeImage(Tiles) (MapIO.java:215-224) is one of
        # the six MapIO map/pixmap methods of N2761
        # (research C8-37 SLOT-B4, Tier B, canonical-only).
        # Frame: pixmap descriptor grid of int colors; mapColor rgba precomputed per tile; GD applies hasColor && !hasBuilding verbatim, Tiles iteration order, y-flip set(x, height-1-y).
        self.assertIn(
            'MapIO.writeImage(Tiles)',
            ledger['N2761']['java_method'],
        )
        for symbol_name in ['source_map_io_write_image_state_input.width', 'source_map_io_write_image_state_input.height', 'source_map_io_write_image_state_input.tiles', 'source_map_io_write_image_state_result.pixmap', 'source_map_io_write_image_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2761']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_map_io_write_image_state',
            ledger['N2761']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapIOWriteImageProof',
            ledger['N2761']['runtime_proof'],
        )
        for name in ['test_c08_map_io_write_image_registration', 'test_all_c08_map_io_write_image_input_evidence_is_exact', 'test_map_io_write_image_state', 'test_reference_graph_and_actual_c08_map_io_write_image']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2761']['tests'])
        for symbol_name in ['source_map_io_write_image_state_input.width', 'source_map_io_write_image_state_input.height', 'source_map_io_write_image_state_input.tiles', 'source_map_io_write_image_state_result.pixmap', 'source_map_io_write_image_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_write_image_state'))
        self.assertTrue(ledger['N2761']['deferred_exprs'])

    def test_all_c08_map_io_write_image_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_write_image_state_input.width', 'source_map_io_write_image_state_input.height', 'source_map_io_write_image_state_input.tiles', 'source_map_io_write_image_state_result.pixmap', 'source_map_io_write_image_state_result.visited']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_write_image_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2761']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_write_image_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (existing map_io_* stems live there), Java order
        # around isImage/colorFor.
        self.assertIn('static func source_map_io_write_image_state(width: int, height: int, tiles: Array) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_color_for_state'), type_io_state.index('static func source_map_io_write_image_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_write_image(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOWriteImageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_WRITE_IMAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
