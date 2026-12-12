import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorBlendProof.gd'

PROOF_KEYS = ['blend_radius_fill', 'blend_source_kept', 'blend_exact_radius_included', 'blend_diag_excluded', 'blend_block_source', 'blend_live_chain', 'blend_negative_radius', 'blend_zero_radius_block_source']

EXPECTED_EXPRS = ['    public void blend(Block floor, Block around, float radius){', '        float r2 = radius*radius;', '        int cap = Mathf.ceil(radius);', '        int max = tiles.width * tiles.height;', '        Floor dest = around.asFloor();', '            if(tile.floor() == floor || tile.block() == floor){', '                        if(cx*cx + cy*cy <= r2){', '                            if(other != null && other.floor() != floor){', '                                other.setFloor(dest);', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_blend_input.width', 'source_basic_generator_blend_input.height', 'source_basic_generator_blend_input.floor', 'source_basic_generator_blend_input.block', 'source_basic_generator_blend_input.floor_block', 'source_basic_generator_blend_input.dest_floor', 'source_basic_generator_blend_input.radius', 'source_basic_generator_blend_result.floor']


class C08BasicGeneratorBlendTests(unittest.TestCase):
    def test_c08_basic_generator_blend_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.blend(Block, Block, float)', ledger['N2717']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2717']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_blend_state', ledger['N2717']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorBlendProof', ledger['N2717']['runtime_proof'])
        for name in ['test_c08_basic_generator_blend_registration', 'test_all_c08_basic_generator_blend_input_evidence_is_exact', 'test_basic_generator_blend_state', 'test_reference_graph_and_actual_c08_basic_generator_blend']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2717']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_blend_state'))
        self.assertTrue(ledger['N2717']['deferred_exprs'])

    def test_all_c08_basic_generator_blend_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_blend_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2717']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_blend_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_near_block_state('), state_text.index('static func source_basic_generator_blend_state('))
        self.assertLess(state_text.index('static func source_basic_generator_blend_state('), state_text.index('static func source_basic_generator_brush_state('))
        self.assertIn('static func source_basic_generator_blend_state(width: int, height: int, floor: Array, block: Array, floor_block: String, dest_floor: String, radius: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_blend(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorBlendProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_BLEND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
