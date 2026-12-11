import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorRemoveWallProof.gd'

PROOF_KEYS = ['remove_wall_center_cleared', 'remove_wall_axis_at_radius_kept', 'remove_wall_non_pred_kept', 'remove_wall_input_unmutated', 'remove_wall_rad_zero', 'remove_wall_empty_pred', 'remove_wall_size_same', 'remove_wall_one_key']

EXPECTED_EXPRS = ['    public void removeWall(int cx, int cy, int rad, Boolf<Block> pred){', '        for(int x = -rad; x <= rad; x++){', '            for(int y = -rad; y <= rad; y++){', '                int wx = cx + x, wy = cy + y;', '                if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', '                    Tile other = tiles.getn(wx, wy);', '                    if(pred.get(other.block())){', '                        other.setBlock(Blocks.air);', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_remove_wall_input.tiles', 'source_basic_generator_remove_wall_input.width', 'source_basic_generator_remove_wall_input.height', 'source_basic_generator_remove_wall_input.cx', 'source_basic_generator_remove_wall_input.cy', 'source_basic_generator_remove_wall_input.rad', 'source_basic_generator_remove_wall_input.pred_blocks', 'source_basic_generator_remove_wall_input.air_block', 'source_basic_generator_remove_wall_result.tiles']


class C08BasicGeneratorRemoveWallTests(unittest.TestCase):
    def test_c08_basic_generator_remove_wall_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.removeWall(int, int, int, Boolf<Block>)', ledger['N2689']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2689']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_remove_wall_state', ledger['N2689']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorRemoveWallProof', ledger['N2689']['runtime_proof'])
        for name in ['test_c08_basic_generator_remove_wall_registration', 'test_all_c08_basic_generator_remove_wall_input_evidence_is_exact', 'test_basic_generator_remove_wall_state', 'test_reference_graph_and_actual_c08_basic_generator_remove_wall']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2689']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_remove_wall_state'))
        self.assertTrue(ledger['N2689']['deferred_exprs'])

    def test_all_c08_basic_generator_remove_wall_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_remove_wall_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2689']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_remove_wall_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_near_air_state('), state_text.index('static func source_basic_generator_remove_wall_state('))
        self.assertLess(state_text.index('static func source_basic_generator_remove_wall_state('), state_text.index('static func source_basic_generator_near_block_state('))
        self.assertIn('static func source_basic_generator_remove_wall_state(tiles: Dictionary, width: int, height: int, cx: int, cy: int, rad: int, pred_blocks: Array, air_block: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_remove_wall(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorRemoveWallProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_REMOVE_WALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
