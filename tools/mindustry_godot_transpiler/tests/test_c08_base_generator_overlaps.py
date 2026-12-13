import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorOverlapsProof.gd'

PROOF_KEYS = ['overlaps_missing_tile', 'overlaps_not_always_replace', 'overlaps_darkness_positive', 'overlaps_darkness_zero', 'overlaps_darkness_negative', 'overlaps_short_circuit_missing', 'overlaps_short_circuit_block', 'overlaps_result_keys']

EXPECTED_EXPRS = ['    static boolean overlaps(int x, int y){', '        Tile tile = world.tiles.get(x, y);', '        return tile == null || !tile.block().alwaysReplace || world.getDarkness(x, y) > 0;']

INPUT_SYMBOLS = ['source_base_generator_overlaps_input.tiles', 'source_base_generator_overlaps_input.width', 'source_base_generator_overlaps_input.height', 'source_base_generator_overlaps_input.x', 'source_base_generator_overlaps_input.y', 'source_base_generator_overlaps_input.darkness', 'source_base_generator_overlaps_result.overlaps', 'source_base_generator_overlaps_result.darkness_evaluated']


class C08BaseGeneratorOverlapsTests(unittest.TestCase):
    def test_c08_base_generator_overlaps_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.overlaps(int, int)', ledger['N2749']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2749']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_overlaps_state', ledger['N2749']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorOverlapsProof', ledger['N2749']['runtime_proof'])
        for name in ['test_c08_base_generator_overlaps_registration', 'test_all_c08_base_generator_overlaps_input_evidence_is_exact', 'test_base_generator_overlaps_state', 'test_reference_graph_and_actual_c08_base_generator_overlaps']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2749']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_overlaps_state'))
        self.assertTrue(ledger['N2749']['deferred_exprs'])

    def test_all_c08_base_generator_overlaps_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_overlaps_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2749']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_overlaps_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_base_generator_set_state'), state_text.index('static func source_base_generator_overlaps_state'))
        self.assertIn('static func source_base_generator_overlaps_state(', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_overlaps(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorOverlapsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_OVERLAPS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
