import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
GET_HEIGHT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TantrosPlanetGeneratorGetHeightProof.gd'

PROOF_KEYS = [
    'get_height_returns_zero',
    'get_height_returns_one_key_envelope',
    'get_height_returns_float',
    'get_height_deterministic',
    'get_height_stateless_across_calls',
    'get_height_result_has_height_key',
    'get_height_is_float_not_int',
    'get_height_not_null',
]

EXPECTED_EXPRS = [
    '    public float getHeight(Vec3 position){',
    '        return 0;',
    'public class TantrosPlanetGenerator extends PlanetGenerator{',
]


class C08TantrosPlanetGeneratorGetHeightTests(unittest.TestCase):
    def test_c08_tantros_planet_generator_get_height_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TantrosPlanetGenerator.getHeight(Vec3)
        # (TantrosPlanetGenerator.java:28-30) is the
        # fourth of the five bundled methods of N2594
        # (C8-23 BACKUP-D, the subclass generator
        # constants):
        #     public float getHeight(Vec3 position){
        #         return 0;
        #     }
        # A trivial-default constant: the Java int
        # literal 0 becomes the GD float 0.0. It takes
        # no params, so no input schema is upserted
        # (the N2486/N2422 zero-param contract
        # precedent). One new result symbol: height.
        # The N2594 ledger entry is shared by all five
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N1803/N1807/
        # N2581/N2582/N2583/N2584/N2585/N2586/N2587/
        # N2589/N2590/N2591/N2592/N2593).
        self.assertIn(
            'TantrosPlanetGenerator.getHeight(Vec3)',
            ledger['N2594']['java_method'],
        )
        self.assertIn(
            'source_tantros_planet_generator_get_height_state_result.height',
            ledger['N2594']['source_symbols'],
        )
        self.assertIn(
            'SourcePlanetGeneratorState.source_tantros_planet_generator_get_height_state',
            ledger['N2594']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TantrosPlanetGeneratorGetHeightProof',
            ledger['N2594']['runtime_proof'],
        )
        for name in [
            'test_c08_tantros_planet_generator_get_height_registration',
            'test_all_c08_tantros_planet_generator_get_height_input_evidence_is_exact',
            'test_tantros_planet_generator_get_height_state',
            'test_reference_graph_and_actual_c08_tantros_planet_generator_get_height',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2594']['tests'])
        for symbol_name in [
            'source_tantros_planet_generator_get_height_state_result.height',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_tantros_planet_generator_get_height_state'))
        self.assertTrue(ledger['N2594']['deferred_exprs'])

    def test_all_c08_tantros_planet_generator_get_height_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_tantros_planet_generator_get_height_state_result.height',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_tantros_planet_generator_get_height_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2594']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tantros_planet_generator_get_height_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # TantrosPlanetGenerator.getHeight(Vec3)
        # (TantrosPlanetGenerator.java:28-30) returns
        # the CONSTANT 0 (a Java int literal, the GD
        # float 0.0). It takes no params (the
        # N2486/N2422 zero-param precedent). This slice
        # ports ONLY the Tantros override: do NOT
        # confuse it with ErekirPlanetGenerator.
        # getHeight() (ErekirPlanetGenerator.java:
        # 37-39) or SerpuloPlanetGenerator.getHeight()
        # (SerpuloPlanetGenerator.java:127-130) --
        # both are Simplex noise via rawHeight, not
        # pure (draft C8-23 §4 trap (2)).
        self.assertIn('static func source_tantros_planet_generator_get_height_state() -> Dictionary:', generator_state)
        self.assertIn('return {"height": 0.0}', generator_state)
        # Placement: the five N2594 functions sit in
        # this file AFTER the N2593 base trio, in
        # alphabetical class order -- Tantros after
        # Serpulo, and within Tantros in Java order
        # (getHeight 28 before getSizeScl 39).
        self.assertLess(
            generator_state.index('static func source_serpulo_planet_generator_is_emissive_state('),
            generator_state.index('static func source_tantros_planet_generator_get_height_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and pins
        # the constant 0.0 as a real float.
        proof = GET_HEIGHT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tantros_planet_generator_get_height(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TantrosPlanetGeneratorGetHeightProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TANTROS_PLANET_GENERATOR_GET_HEIGHT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
