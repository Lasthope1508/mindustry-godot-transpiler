import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorTrimDarkProof.gd'

PROOF_KEYS = ['trim_center_and_cross', 'trim_corners_kept', 'trim_oob_darkness_counts', 'trim_zero_not_dark', 'trim_negative_not_dark', 'trim_all_dark_all_wall', 'trim_input_unmutated', 'trim_one_key']

EXPECTED_EXPRS = ['    public void trimDark(){', '            boolean any = world.getDarkness(tile.x, tile.y) > 0;', '                any = world.getDarkness(tile.x + Geometry.d4[i].x, tile.y + Geometry.d4[i].y) > 0;', '            if(any){', '                tile.setBlock(tile.floor().wall);', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_trim_dark_input.width', 'source_basic_generator_trim_dark_input.height', 'source_basic_generator_trim_dark_input.block', 'source_basic_generator_trim_dark_input.wall', 'source_basic_generator_trim_dark_input.darkness', 'source_basic_generator_trim_dark_result.block']


class C08BasicGeneratorTrimDarkTests(unittest.TestCase):
    def test_c08_basic_generator_trim_dark_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.trimDark()', ledger['N2717']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2717']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_trim_dark_state', ledger['N2717']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorTrimDarkProof', ledger['N2717']['runtime_proof'])
        for name in ['test_c08_basic_generator_trim_dark_registration', 'test_all_c08_basic_generator_trim_dark_input_evidence_is_exact', 'test_basic_generator_trim_dark_state', 'test_reference_graph_and_actual_c08_basic_generator_trim_dark']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2717']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_trim_dark_state'))
        self.assertTrue(ledger['N2717']['deferred_exprs'])

    def test_all_c08_basic_generator_trim_dark_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_trim_dark_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2717']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_trim_dark_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_erase_state('), state_text.index('static func source_basic_generator_trim_dark_state('))
        self.assertLess(state_text.index('static func source_basic_generator_trim_dark_state('), state_text.index('static func source_basic_generator_inverse_flood_fill_state('))
        self.assertIn('static func source_basic_generator_trim_dark_state(width: int, height: int, block: Array, wall: Array, darkness: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_trim_dark(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorTrimDarkProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_TRIM_DARK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
