import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
GET_SECTOR_SIZE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AsteroidGeneratorGetSectorSizeProof.gd'

PROOF_KEYS = [
    'get_sector_size_returns_500',
    'get_sector_size_returns_one_key_envelope',
    'get_sector_size_returns_int',
    'get_sector_size_deterministic',
    'get_sector_size_stateless_across_calls',
    'get_sector_size_result_has_sector_size_key',
    'get_sector_size_is_int_not_float',
    'get_sector_size_not_null',
]

EXPECTED_EXPRS = [
    '    public int getSectorSize(Sector sector){',
    '        return 500;',
    'public class AsteroidGenerator extends BlankPlanetGenerator{',
]


class C08AsteroidGeneratorGetSectorSizeTests(unittest.TestCase):
    def test_c08_asteroid_generator_get_sector_size_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # AsteroidGenerator.getSectorSize(Sector)
        # (AsteroidGenerator.java:157-159) is the
        # first of the five bundled methods of N2594
        # (C8-23 BACKUP-D, the subclass generator
        # constants):
        #     public int getSectorSize(Sector sector){
        #         return 500;
        #     }
        # A trivial-default constant: the sector size
        # of an asteroid is always 500. It takes no
        # params, so no input schema is upserted (the
        # N2486/N2422 zero-param contract precedent).
        # One new result symbol: sector_size.
        # The N2594 ledger entry is shared by all five
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N1803/N1807/
        # N2581/N2582/N2583/N2584/N2585/N2586/N2587/
        # N2589/N2590/N2591/N2592/N2593).
        self.assertIn(
            'AsteroidGenerator.getSectorSize(Sector)',
            ledger['N2594']['java_method'],
        )
        self.assertIn(
            'source_asteroid_generator_get_sector_size_state_result.sector_size',
            ledger['N2594']['source_symbols'],
        )
        self.assertIn(
            'SourcePlanetGeneratorState.source_asteroid_generator_get_sector_size_state',
            ledger['N2594']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AsteroidGeneratorGetSectorSizeProof',
            ledger['N2594']['runtime_proof'],
        )
        for name in [
            'test_c08_asteroid_generator_get_sector_size_registration',
            'test_all_c08_asteroid_generator_get_sector_size_input_evidence_is_exact',
            'test_asteroid_generator_get_sector_size_state',
            'test_reference_graph_and_actual_c08_asteroid_generator_get_sector_size',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2594']['tests'])
        for symbol_name in [
            'source_asteroid_generator_get_sector_size_state_result.sector_size',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_asteroid_generator_get_sector_size_state'))
        self.assertTrue(ledger['N2594']['deferred_exprs'])

    def test_all_c08_asteroid_generator_get_sector_size_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_asteroid_generator_get_sector_size_state_result.sector_size',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_asteroid_generator_get_sector_size_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/AsteroidGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2594']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_asteroid_generator_get_sector_size_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # AsteroidGenerator.getSectorSize(Sector)
        # (AsteroidGenerator.java:157-159) returns the
        # CONSTANT 500. It takes no params (the
        # N2486/N2422 zero-param precedent). This slice
        # ports ONLY getSectorSize: it does NOT touch
        # the base PlanetGenerator.getSectorSize()
        # (PlanetGenerator.java:177-180, N2593) -- the
        # base takes two precomputed floats because
        # getSizeScl() is virtual, while this override
        # is a plain constant.
        self.assertIn('static func source_asteroid_generator_get_sector_size_state() -> Dictionary:', generator_state)
        self.assertIn('return {"sector_size": 500}', generator_state)
        # Placement: the five N2594 functions sit in
        # this file AFTER the N2593 base trio, in
        # alphabetical class order -- AsteroidGenerator
        # first, right after the base getSectorSize
        # (the last N2593 function).
        self.assertLess(
            generator_state.index('static func source_planet_generator_get_sector_size_state('),
            generator_state.index('static func source_asteroid_generator_get_sector_size_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and pins
        # the constant 500 as a real int.
        proof = GET_SECTOR_SIZE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_asteroid_generator_get_sector_size(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AsteroidGeneratorGetSectorSizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ASTEROID_GENERATOR_GET_SECTOR_SIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
