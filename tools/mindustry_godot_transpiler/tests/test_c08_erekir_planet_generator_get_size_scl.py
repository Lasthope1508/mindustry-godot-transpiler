import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
GET_SIZE_SCL_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirPlanetGeneratorGetSizeSclProof.gd'

PROOF_KEYS = [
    'get_size_scl_returns_2568',
    'get_size_scl_returns_one_key_envelope',
    'get_size_scl_returns_float',
    'get_size_scl_deterministic',
    'get_size_scl_stateless_across_calls',
    'get_size_scl_result_has_size_scl_key',
    'get_size_scl_is_float_not_int',
    'get_size_scl_not_null',
]

EXPECTED_EXPRS = [
    '    public float getSizeScl(){',
    '        return 2000 * 1.07f * 6f / 5f;',
    'public class ErekirPlanetGenerator extends PlanetGenerator{',
]


class C08ErekirPlanetGeneratorGetSizeSclTests(unittest.TestCase):
    def test_c08_erekir_planet_generator_get_size_scl_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ErekirPlanetGenerator.getSizeScl()
        # (ErekirPlanetGenerator.java:52-54) is the
        # second of the five bundled methods of N2594
        # (C8-23 BACKUP-D, the subclass generator
        # constants):
        #     public float getSizeScl(){
        #         return 2000 * 1.07f * 6f / 5f;
        #     }
        # A trivial-default constant: the float32
        # chain 2000 * 1.07f * 6f / 5f evaluates to
        # exactly 2568.0 (verified with struct.pack).
        # It takes no params, so no input schema is
        # upserted (the N2486/N2422 zero-param
        # contract precedent). One new result symbol:
        # size_scl.
        # The N2594 ledger entry is shared by all five
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N1803/N1807/
        # N2581/N2582/N2583/N2584/N2585/N2586/N2587/
        # N2589/N2590/N2591/N2592/N2593).
        self.assertIn(
            'ErekirPlanetGenerator.getSizeScl()',
            ledger['N2594']['java_method'],
        )
        self.assertIn(
            'source_erekir_planet_generator_get_size_scl_state_result.size_scl',
            ledger['N2594']['source_symbols'],
        )
        self.assertIn(
            'SourcePlanetGeneratorState.source_erekir_planet_generator_get_size_scl_state',
            ledger['N2594']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ErekirPlanetGeneratorGetSizeSclProof',
            ledger['N2594']['runtime_proof'],
        )
        for name in [
            'test_c08_erekir_planet_generator_get_size_scl_registration',
            'test_all_c08_erekir_planet_generator_get_size_scl_input_evidence_is_exact',
            'test_erekir_planet_generator_get_size_scl_state',
            'test_reference_graph_and_actual_c08_erekir_planet_generator_get_size_scl',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2594']['tests'])
        for symbol_name in [
            'source_erekir_planet_generator_get_size_scl_state_result.size_scl',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_get_size_scl_state'))
        self.assertTrue(ledger['N2594']['deferred_exprs'])

    def test_all_c08_erekir_planet_generator_get_size_scl_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_erekir_planet_generator_get_size_scl_state_result.size_scl',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_planet_generator_get_size_scl_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2594']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_planet_generator_get_size_scl_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # ErekirPlanetGenerator.getSizeScl()
        # (ErekirPlanetGenerator.java:52-54) returns
        # the CONSTANT 2568.0 (the float32 chain
        # 2000 * 1.07f * 6f / 5f -- only the final
        # value is pinned, never the intermediates,
        # draft C8-23 §4 trap (3)). It takes no params
        # (the N2486/N2422 zero-param precedent).
        # This slice ports ONLY getSizeScl: it does
        # NOT touch ErekirPlanetGenerator.getHeight()
        # (ErekirPlanetGenerator.java:37-39, Simplex
        # noise via rawHeight -- not pure).
        self.assertIn('static func source_erekir_planet_generator_get_size_scl_state() -> Dictionary:', generator_state)
        self.assertIn('return {"size_scl": 2568.0}', generator_state)
        # Placement: the five N2594 functions sit in
        # this file AFTER the N2593 base trio, in
        # alphabetical class order -- Erekir after
        # Asteroid.
        self.assertLess(
            generator_state.index('static func source_asteroid_generator_get_sector_size_state('),
            generator_state.index('static func source_erekir_planet_generator_get_size_scl_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and pins
        # the constant 2568.0 as a real float.
        proof = GET_SIZE_SCL_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_planet_generator_get_size_scl(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirPlanetGeneratorGetSizeSclProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_PLANET_GENERATOR_GET_SIZE_SCL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
