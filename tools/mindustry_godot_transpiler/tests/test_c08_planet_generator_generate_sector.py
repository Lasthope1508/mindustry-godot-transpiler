import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorGenerateSectorProof.gd'

PROOF_KEYS = ['generate_sector_identity', 'generate_sector_ops_empty', 'generate_sector_null', 'generate_sector_fresh_ops', 'generate_sector_no_mutation', 'generate_sector_second_identity', 'generate_sector_ops_type', 'generate_sector_keys']

EXPECTED_EXPRS = ['    public void generateSector(Sector sector){']

INPUT_SYMBOLS = ['source_planet_generator_generate_sector_state_input.sector', 'source_planet_generator_generate_sector_state_result.ops', 'source_planet_generator_generate_sector_state_result.sector']


class C08PlanetGeneratorGenerateSectorTests(unittest.TestCase):
    def test_c08_planet_generator_generate_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PlanetGenerator.generateSector(Sector)', ledger['N2830']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2830']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_planet_generator_generate_sector_state', ledger['N2830']['godot_owner'])
        self.assertIn('/root/C08PlanetGeneratorGenerateSectorProof', ledger['N2830']['runtime_proof'])
        for name in ['test_c08_planet_generator_generate_sector_registration', 'test_all_c08_planet_generator_generate_sector_input_evidence_is_exact', 'test_planet_generator_generate_sector_state', 'test_reference_graph_and_actual_c08_planet_generator_generate_sector']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2830']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_generate_sector_state'))
        self.assertTrue(ledger['N2830']['deferred_exprs'])

    def test_all_c08_planet_generator_generate_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_generate_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2830']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_generate_sector_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_generator_generate_sector_state(sector: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_planet_generator_generate_sector_state('),
            state.index('static func source_planet_generator_on_sector_captured_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_generate_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorGenerateSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_GENERATE_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
