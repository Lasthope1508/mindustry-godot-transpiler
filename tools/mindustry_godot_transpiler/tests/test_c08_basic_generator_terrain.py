import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorTerrainProof.gd'

PROOF_KEYS = ['terrain_rocks_formula', 'terrain_centre_distance', 'terrain_edge_bonus', 'terrain_edge_bonus_fades', 'terrain_no_bonus_at_transition', 'terrain_threshold_strict', 'terrain_below_keeps_block', 'terrain_visited_x_major']

EXPECTED_EXPRS = ['    public void terrain(Block dst, float scl, float mag, float cmag){', '            double rocks = noise(x, y, 5, 0.5, scl) * mag', '            + Mathf.dst((float)x / width, (float)y / height, 0.5f, 0.5f) * cmag;', '            double edgeDist = Math.min(x, Math.min(y, Math.min(Math.abs(x - (width - 1)), Math.abs(y - (height - 1)))));', '            double transition = 5;', '            if(edgeDist < transition){', '                rocks += (transition - edgeDist) / transition / 1.5;', '            if(rocks > 0.9){', '                block = dst;']

INPUT_SYMBOLS = ['source_basic_generator_terrain_input.width', 'source_basic_generator_terrain_input.height', 'source_basic_generator_terrain_input.block', 'source_basic_generator_terrain_input.dst', 'source_basic_generator_terrain_input.scl', 'source_basic_generator_terrain_input.mag', 'source_basic_generator_terrain_input.cmag', 'source_basic_generator_terrain_input.noise', 'source_basic_generator_terrain_result.block', 'source_basic_generator_terrain_result.rocks', 'source_basic_generator_terrain_result.visited']


class C08BasicGeneratorTerrainTests(unittest.TestCase):
    def test_c08_basic_generator_terrain_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.terrain(Block, float, float, float)', ledger['N2786']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2786']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_terrain_state', ledger['N2786']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorTerrainProof', ledger['N2786']['runtime_proof'])
        for name in ['test_c08_basic_generator_terrain_registration', 'test_all_c08_basic_generator_terrain_input_evidence_is_exact', 'test_basic_generator_terrain_state', 'test_reference_graph_and_actual_c08_basic_generator_terrain']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2786']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_terrain_state'))
        self.assertTrue(ledger['N2786']['deferred_exprs'])

    def test_all_c08_basic_generator_terrain_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_terrain_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2786']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_terrain_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_cliffs_state('), state_text.index('static func source_basic_generator_terrain_state('))
        self.assertLess(state_text.index('static func source_basic_generator_terrain_state('), state_text.index('static func source_basic_generator_overlay_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_terrain(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorTerrainProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_TERRAIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
