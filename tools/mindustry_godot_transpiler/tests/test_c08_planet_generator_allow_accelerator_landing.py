import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
ALLOW_ACCELERATOR_LANDING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorAllowAcceleratorLandingProof.gd'

PROOF_KEYS = [
    'allow_accelerator_landing_false',
    'allow_accelerator_landing_true',
    'allow_accelerator_landing_returns_one_key_envelope',
    'allow_accelerator_landing_returns_bool',
    'allow_accelerator_landing_deterministic',
    'allow_accelerator_landing_stateless_across_calls',
    'allow_accelerator_landing_is_bool_not_int',
    'allow_accelerator_landing_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean allowAcceleratorLanding(Sector sector){',
    '        return sector.planet.allowLaunchToNumbered;',
    'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{',
]


class C08PlanetGeneratorAllowAcceleratorLandingTests(unittest.TestCase):
    def test_c08_planet_generator_allow_accelerator_landing_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PlanetGenerator.allowAcceleratorLanding(Sector)
        # (PlanetGenerator.java:98-100) is the first of
        # the three bundled methods of N2593 (C8-23
        # SLOT-C, the PlanetGenerator base trio):
        #     public boolean allowAcceleratorLanding(Sector sector){
        #         return sector.planet.allowLaunchToNumbered;
        #     }
        # A field passthrough: the frame carries the
        # planet flag allowLaunchToNumbered
        # (Planet.java:137, `allowLaunchToNumbered =
        # true`) as a precomputed bool -- never the live
        # Sector or Planet. One input symbol
        # (allow_launch_to_numbered) + one result symbol
        # (allow_accelerator_landing). The N2593 ledger
        # entry is shared by all three bundled methods,
        # so this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator precedent
        # of N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592).
        self.assertIn(
            'PlanetGenerator.allowAcceleratorLanding(Sector)',
            ledger['N2593']['java_method'],
        )
        self.assertIn(
            'source_planet_generator_allow_accelerator_landing_state_input.allow_launch_to_numbered',
            ledger['N2593']['source_symbols'],
        )
        self.assertIn(
            'source_planet_generator_allow_accelerator_landing_state_result.allow_accelerator_landing',
            ledger['N2593']['source_symbols'],
        )
        self.assertIn(
            'SourcePlanetGeneratorState.source_planet_generator_allow_accelerator_landing_state',
            ledger['N2593']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGeneratorAllowAcceleratorLandingProof',
            ledger['N2593']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_generator_allow_accelerator_landing_registration',
            'test_all_c08_planet_generator_allow_accelerator_landing_input_evidence_is_exact',
            'test_planet_generator_allow_accelerator_landing_state',
            'test_reference_graph_and_actual_c08_planet_generator_allow_accelerator_landing',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2593']['tests'])
        for symbol_name in [
            'source_planet_generator_allow_accelerator_landing_state_input.allow_launch_to_numbered',
            'source_planet_generator_allow_accelerator_landing_state_result.allow_accelerator_landing',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_allow_accelerator_landing_state'))
        self.assertTrue(ledger['N2593']['deferred_exprs'])

    def test_all_c08_planet_generator_allow_accelerator_landing_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_planet_generator_allow_accelerator_landing_state_input.allow_launch_to_numbered',
            'source_planet_generator_allow_accelerator_landing_state_result.allow_accelerator_landing',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_allow_accelerator_landing_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2593']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_allow_accelerator_landing_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # PlanetGenerator.allowAcceleratorLanding(Sector)
        # (PlanetGenerator.java:98-100) is a field
        # passthrough of the planet flag
        # allowLaunchToNumbered (Planet.java:137). The
        # frame carries the flag as a precomputed bool --
        # never the live Sector or Planet. This slice
        # ports ONLY allowAcceleratorLanding: it does NOT
        # touch getSizeScl() (PlanetGenerator.java:
        # 173-175, the second N2593 method) or
        # getSectorSize() (PlanetGenerator.java:177-180,
        # the third), and it does NOT port
        # Sector.getSize() (Sector.java:204, a call-site
        # of getSectorSize).
        self.assertIn('class_name SourcePlanetGeneratorState', generator_state)
        self.assertIn('static func source_planet_generator_allow_accelerator_landing_state(allow_launch_to_numbered: bool) -> Dictionary:', generator_state)
        self.assertIn('return {"allow_accelerator_landing": allow_launch_to_numbered}', generator_state)
        # Placement: the three N2593 functions sit in
        # this NEW file in Java order
        # allowAcceleratorLanding (98) -> getSizeScl
        # (173) -> getSectorSize (177).
        self.assertLess(
            generator_state.index('static func source_planet_generator_allow_accelerator_landing_state('),
            generator_state.index('static func source_planet_generator_get_size_scl_state('),
        )
        self.assertLess(
            generator_state.index('static func source_planet_generator_allow_accelerator_landing_state('),
            generator_state.index('static func source_planet_generator_get_sector_size_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins both values of the
        # precomputed flag as a real bool.
        proof = ALLOW_ACCELERATOR_LANDING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_allow_accelerator_landing(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorAllowAcceleratorLandingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_ALLOW_ACCELERATOR_LANDING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
