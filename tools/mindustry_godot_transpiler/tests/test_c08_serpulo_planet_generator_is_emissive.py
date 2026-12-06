import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
IS_EMISSIVE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorIsEmissiveProof.gd'

PROOF_KEYS = [
    'is_emissive_returns_true',
    'is_emissive_returns_one_key_envelope',
    'is_emissive_returns_bool',
    'is_emissive_deterministic',
    'is_emissive_stateless_across_calls',
    'is_emissive_result_has_is_emissive_key',
    'is_emissive_is_bool_not_int',
    'is_emissive_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean isEmissive(){',
    '        return true;',
    'public class SerpuloPlanetGenerator extends PlanetGenerator{',
]


class C08SerpuloPlanetGeneratorIsEmissiveTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_is_emissive_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SerpuloPlanetGenerator.isEmissive()
        # (SerpuloPlanetGenerator.java:87-89) is the
        # third of the five bundled methods of N2594
        # (C8-23 BACKUP-D, the subclass generator
        # constants):
        #     public boolean isEmissive(){
        #         return true;
        #     }
        # A trivial-default constant: Serpulo is always
        # emissive. It takes no params, so no input
        # schema is upserted (the N2486/N2422
        # zero-param contract precedent). One new
        # result symbol: is_emissive.
        # The N2594 ledger entry is shared by all five
        # bundled methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N1803/N1807/
        # N2581/N2582/N2583/N2584/N2585/N2586/N2587/
        # N2589/N2590/N2591/N2592/N2593).
        self.assertIn(
            'SerpuloPlanetGenerator.isEmissive()',
            ledger['N2594']['java_method'],
        )
        self.assertIn(
            'source_serpulo_planet_generator_is_emissive_state_result.is_emissive',
            ledger['N2594']['source_symbols'],
        )
        self.assertIn(
            'SourcePlanetGeneratorState.source_serpulo_planet_generator_is_emissive_state',
            ledger['N2594']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SerpuloPlanetGeneratorIsEmissiveProof',
            ledger['N2594']['runtime_proof'],
        )
        for name in [
            'test_c08_serpulo_planet_generator_is_emissive_registration',
            'test_all_c08_serpulo_planet_generator_is_emissive_input_evidence_is_exact',
            'test_serpulo_planet_generator_is_emissive_state',
            'test_reference_graph_and_actual_c08_serpulo_planet_generator_is_emissive',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2594']['tests'])
        for symbol_name in [
            'source_serpulo_planet_generator_is_emissive_state_result.is_emissive',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_is_emissive_state'))
        self.assertTrue(ledger['N2594']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_is_emissive_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_serpulo_planet_generator_is_emissive_state_result.is_emissive',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_is_emissive_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2594']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_is_emissive_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # SerpuloPlanetGenerator.isEmissive()
        # (SerpuloPlanetGenerator.java:87-89) returns
        # the CONSTANT true. It takes no params (the
        # N2486/N2422 zero-param precedent). This slice
        # ports ONLY the Serpulo override: the decl is
        # also shared with the HexMesher interface
        # default (false, graphics cluster -> C11, NOT
        # in the C08 inventory) -- the decl+return
        # pair is empty, so this is not a twin
        # (draft C8-23 §4 trap (1)).
        self.assertIn('static func source_serpulo_planet_generator_is_emissive_state() -> Dictionary:', generator_state)
        self.assertIn('return {"is_emissive": true}', generator_state)
        # Placement: the five N2594 functions sit in
        # this file AFTER the N2593 base trio, in
        # alphabetical class order -- Serpulo after
        # Erekir.
        self.assertLess(
            generator_state.index('static func source_erekir_planet_generator_get_size_scl_state('),
            generator_state.index('static func source_serpulo_planet_generator_is_emissive_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and pins
        # the constant true as a real bool (typeof
        # checks -- the N2583 lesson: `bool != int` is
        # a script error in GDScript 4.6).
        proof = IS_EMISSIVE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_is_emissive(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorIsEmissiveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_IS_EMISSIVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
