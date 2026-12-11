import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorBrushProof.gd'

PROOF_KEYS = ['brush_two_centers', 'brush_axis_kept', 'brush_empty_path', 'brush_duplicate_path', 'brush_input_unmutated', 'brush_edge_clip', 'brush_size_same', 'brush_one_key']

EXPECTED_EXPRS = ['    public void brush(Seq<Tile> path, int rad){', '        path.each(tile -> erase(tile.x, tile.y, rad));', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_brush_input.tiles', 'source_basic_generator_brush_input.width', 'source_basic_generator_brush_input.height', 'source_basic_generator_brush_input.path', 'source_basic_generator_brush_input.rad', 'source_basic_generator_brush_input.air_block', 'source_basic_generator_brush_result.tiles']


class C08BasicGeneratorBrushTests(unittest.TestCase):
    def test_c08_basic_generator_brush_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.brush(Seq<Tile>, int)', ledger['N2689']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2689']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_brush_state', ledger['N2689']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorBrushProof', ledger['N2689']['runtime_proof'])
        for name in ['test_c08_basic_generator_brush_registration', 'test_all_c08_basic_generator_brush_input_evidence_is_exact', 'test_basic_generator_brush_state', 'test_reference_graph_and_actual_c08_basic_generator_brush']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2689']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_brush_state'))
        self.assertTrue(ledger['N2689']['deferred_exprs'])

    def test_all_c08_basic_generator_brush_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_brush_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2689']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_brush_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_near_block_state('), state_text.index('static func source_basic_generator_brush_state('))
        self.assertLess(state_text.index('static func source_basic_generator_brush_state('), state_text.index('static func source_basic_generator_erase_state('))
        self.assertIn('static func source_basic_generator_brush_state(tiles: Dictionary, width: int, height: int, path: Array, rad: int, air_block: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_brush(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorBrushProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_BRUSH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
