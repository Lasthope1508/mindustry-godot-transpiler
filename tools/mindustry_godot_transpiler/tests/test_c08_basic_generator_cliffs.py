import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorCliffsProof.gd'

PROOF_KEYS = ['cliffs_full_rotation_byte_wrap', 'cliffs_skipped_data_passthrough', 'cliffs_all_static_becomes_air', 'cliffs_edge_bitmask', 'cliffs_existing_cliff_kept', 'cliffs_partial_bitmask', 'cliffs_input_unmutated', 'cliffs_two_keys']

EXPECTED_EXPRS = ['    public void cliffs(){', '            if(!tile.block().isStatic() || tile.block() == Blocks.cliff) continue;', '                Tile other = tiles.get(tile.x + Geometry.d8[i].x, tile.y + Geometry.d8[i].y);', '                if(other != null && !other.block().isStatic()){', '                    rotation |= (1 << i);', '            if(rotation != 0){', '                tile.setBlock(Blocks.cliff);', '            tile.data = (byte)rotation;', '            if(tile.block() != Blocks.cliff && tile.block().isStatic()){', 'public abstract class BasicGenerator implements WorldGenerator{']

INPUT_SYMBOLS = ['source_basic_generator_cliffs_input.width', 'source_basic_generator_cliffs_input.height', 'source_basic_generator_cliffs_input.block', 'source_basic_generator_cliffs_input.is_static', 'source_basic_generator_cliffs_input.data', 'source_basic_generator_cliffs_input.cliff_block', 'source_basic_generator_cliffs_input.air_block', 'source_basic_generator_cliffs_result.block', 'source_basic_generator_cliffs_result.data']


class C08BasicGeneratorCliffsTests(unittest.TestCase):
    def test_c08_basic_generator_cliffs_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.cliffs()', ledger['N2717']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2717']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_cliffs_state', ledger['N2717']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorCliffsProof', ledger['N2717']['runtime_proof'])
        for name in ['test_c08_basic_generator_cliffs_registration', 'test_all_c08_basic_generator_cliffs_input_evidence_is_exact', 'test_basic_generator_cliffs_state', 'test_reference_graph_and_actual_c08_basic_generator_cliffs']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2717']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_cliffs_state'))
        self.assertTrue(ledger['N2717']['deferred_exprs'])

    def test_all_c08_basic_generator_cliffs_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_cliffs_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2717']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_cliffs_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tantros_planet_generator_get_size_scl_state('), state_text.index('static func source_basic_generator_cliffs_state('))
        self.assertLess(state_text.index('static func source_basic_generator_cliffs_state('), state_text.index('static func source_basic_generator_cells_state('))
        self.assertIn('static func source_basic_generator_cliffs_state(width: int, height: int, block: Array, is_static: Array, data: Array, cliff_block: String, air_block: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_cliffs(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorCliffsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_CLIFFS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
