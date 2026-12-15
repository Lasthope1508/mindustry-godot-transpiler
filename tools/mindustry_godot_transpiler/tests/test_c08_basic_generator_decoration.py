import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorDecorationProof.gd'

PROOF_KEYS = ['decoration_writes_floor_decoration', 'decoration_near_block_blocks', 'decoration_near_air_ok', 'decoration_near_null_ok', 'decoration_chance_false_keeps', 'decoration_no_surface_keeps', 'decoration_non_air_keeps', 'decoration_visited_x_major']

EXPECTED_EXPRS = ['    public void decoration(float chance){', '            for(int i = 0; i < 4; i++){', '                Tile near = world.tile(x + Geometry.d4[i].x, y + Geometry.d4[i].y);', '                if(near != null && near.block() != Blocks.air){', '            if(rand.chance(chance) && floor.asFloor().hasSurface() && block == Blocks.air){', '                block = floor.asFloor().decoration;']

INPUT_SYMBOLS = ['source_basic_generator_decoration_input.width', 'source_basic_generator_decoration_input.height', 'source_basic_generator_decoration_input.block', 'source_basic_generator_decoration_input.floor_decoration', 'source_basic_generator_decoration_input.has_surface', 'source_basic_generator_decoration_input.air_block', 'source_basic_generator_decoration_input.chance', 'source_basic_generator_decoration_input.chance_result', 'source_basic_generator_decoration_input.near_block', 'source_basic_generator_decoration_result.block', 'source_basic_generator_decoration_result.visited', 'source_basic_generator_decoration_result.chance_evaluated', 'source_basic_generator_decoration_result.near_checked']


class C08BasicGeneratorDecorationTests(unittest.TestCase):
    def test_c08_basic_generator_decoration_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.decoration(float)', ledger['N2786']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2786']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_decoration_state', ledger['N2786']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorDecorationProof', ledger['N2786']['runtime_proof'])
        for name in ['test_c08_basic_generator_decoration_registration', 'test_all_c08_basic_generator_decoration_input_evidence_is_exact', 'test_basic_generator_decoration_state', 'test_reference_graph_and_actual_c08_basic_generator_decoration']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2786']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_decoration_state'))
        self.assertTrue(ledger['N2786']['deferred_exprs'])

    def test_all_c08_basic_generator_decoration_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_decoration_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2786']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_decoration_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_near_block_state('), state_text.index('static func source_basic_generator_decoration_state('))
        self.assertLess(state_text.index('static func source_basic_generator_decoration_state('), state_text.index('static func source_basic_generator_blend_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_decoration(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorDecorationProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_DECORATION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
