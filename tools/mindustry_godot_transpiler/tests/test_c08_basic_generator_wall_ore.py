import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorWallOreProof.gd'

PROOF_KEYS = ['dest_replaces_src', 'live_neighbor_mutation', 'air_gate', 'noise_short_circuit', 'overlay_variant', 'overlay_block_unchanged', 'strict_thresh', 'visited_count']

EXPECTED_EXPRS = ['    public void wallOre(Block src, Block dest, float scl, float thresh){', '        boolean overlay = dest.isOverlay();', '                for(Point2 p : Geometry.d8){', '                if(empty && noise(x + 78, y, 4, 0.7f, scl, 1f) > thresh && block == src){']

INPUT_SYMBOLS = ['source_basic_generator_wall_ore_state_input.width', 'source_basic_generator_wall_ore_state_input.height', 'source_basic_generator_wall_ore_state_result.block', 'source_basic_generator_wall_ore_state_result.ore']


class C08BasicGeneratorWallOreTests(unittest.TestCase):
    def test_c08_basic_generator_wall_ore_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.wallOre(Block, Block, float, float)', ledger['N2804']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2804']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_wall_ore_state', ledger['N2804']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorWallOreProof', ledger['N2804']['runtime_proof'])
        for name in ['test_c08_basic_generator_wall_ore_registration', 'test_all_c08_basic_generator_wall_ore_input_evidence_is_exact', 'test_basic_generator_wall_ore_state', 'test_reference_graph_and_actual_c08_basic_generator_wall_ore']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2804']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_wall_ore_state'))
        self.assertTrue(ledger['N2804']['deferred_exprs'])

    def test_all_c08_basic_generator_wall_ore_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_wall_ore_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2804']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_wall_ore_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_basic_generator_wall_ore_state(', state)
        self.assertLess(state.index('static func source_basic_generator_ore_around_state('), state.index('static func source_basic_generator_wall_ore_state('))
        self.assertLess(state.index('static func source_basic_generator_wall_ore_state('), state.index('static func source_basic_generator_cliffs_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_wall_ore(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorWallOreProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_WALL_ORE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
