import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PLANET_GENERATOR_ALLOW_LANDING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorAllowLandingProof.gd'

PROOF_KEYS = ['allow_landing_all_true', 'allow_landing_flag_false_blocks', 'allow_landing_has_base_only', 'allow_landing_near_base_only', 'allow_landing_no_base_anywhere', 'allow_landing_flag_false_with_bases', 'allow_landing_returns_bool', 'allow_landing_result_has_key']

EXPECTED_EXPRS = [
    '    public boolean allowLanding(Sector sector){',
    '        return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(Sector::hasBase));',
    'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{',
]

INPUT_SYMBOLS = ['source_planet_generator_allow_landing_state_input.allow_launch_to_numbered', 'source_planet_generator_allow_landing_state_input.has_base', 'source_planet_generator_allow_landing_state_input.any_near_has_base', 'source_planet_generator_allow_landing_state_result.allow_landing']


class C08PlanetGeneratorAllowLandingTests(unittest.TestCase):
    def test_c08_planet_generator_allow_landing_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PlanetGenerator.allowLanding(Sector) (PlanetGenerator.java:55-56) is the
        # fourth of the seven bundled methods of N2629 (C8-28 SLOT-A11, Tier A, draft section 4 --
        # the whole mixed-singles bundle bundles into
        # one slice number: same frame style, mirror
        # java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
        #     public boolean allowLanding(Sector sector){
        #         return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(Sector::hasBase));
        # on `public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{` (PlanetGenerator.java).
        # The N2629 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628).
        self.assertIn(
            'PlanetGenerator.allowLanding(Sector)',
            ledger['N2629']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2629']['source_symbols'])
        self.assertIn(
            'SourcePlanetGeneratorState.source_planet_generator_allow_landing_state',
            ledger['N2629']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGeneratorAllowLandingProof',
            ledger['N2629']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_generator_allow_landing_registration',
            'test_all_c08_planet_generator_allow_landing_input_evidence_is_exact',
            'test_planet_generator_allow_landing_state',
            'test_reference_graph_and_actual_c08_planet_generator_allow_landing',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2629']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_allow_landing_state'))
        self.assertTrue(ledger['N2629']['deferred_exprs'])

    def test_all_c08_planet_generator_allow_landing_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_allow_landing_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2629']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_allow_landing_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # PlanetGenerator.allowLanding(Sector) (PlanetGenerator.java:55-56)
        #         return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(Sector::hasBase));
        # A pure AND/OR over three precomputed bools: the
        # planet allows numbered launches, and the sector
        # either has a base or has a neighbour with a base.
        for line in ['static func source_planet_generator_allow_landing_state(allow_launch_to_numbered: bool, has_base: bool, any_near_has_base: bool) -> Dictionary:', 'return {"allow_landing": allow_launch_to_numbered and (has_base or any_near_has_base)}']:
            with self.subTest(line=line):
                self.assertIn(line, generator_state)
        # Placement: allowLanding (Java 55) sits before
        # allowAcceleratorLanding (Java 98) in the PlanetGenerator family.
        self.assertLess(
            generator_state.index('static func source_planet_generator_allow_landing_state('),
            generator_state.index('static func source_planet_generator_allow_accelerator_landing_state('),
        )
        self.assertLess(
            generator_state.index('static func source_planet_generator_allow_landing_state('),
            generator_state.index('static func source_planet_generator_get_size_scl_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PLANET_GENERATOR_ALLOW_LANDING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_allow_landing(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorAllowLandingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_ALLOW_LANDING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
