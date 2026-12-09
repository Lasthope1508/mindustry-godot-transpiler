import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorAllowNumberedLaunchProof.gd'

PROOF_KEYS = ['allow_numbered_launch_value', 'allow_numbered_launch_is_bool', 'allow_numbered_launch_idempotent', 'allow_numbered_launch_returns_bool', 'allow_numbered_launch_result_has_key', 'allow_numbered_launch_result_size_one', 'allow_numbered_launch_playing_core', 'allow_numbered_launch_no_core']

EXPECTED_EXPRS = ['    public boolean allowNumberedLaunch(Sector s){', '        return s.hasBase() && !s.isAttacked() && (s.info.bestCoreType.size >= 4 || s.isBeingPlayed() && state.rules.defaultTeam.cores().contains(b -> b.block.size >= 4));', 'public class SerpuloPlanetGenerator extends PlanetGenerator{']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_allow_numbered_launch_input.has_base', 'source_serpulo_planet_generator_allow_numbered_launch_input.is_attacked', 'source_serpulo_planet_generator_allow_numbered_launch_input.best_core_type_size', 'source_serpulo_planet_generator_allow_numbered_launch_input.is_being_played', 'source_serpulo_planet_generator_allow_numbered_launch_input.any_default_team_core_size_ge_4', 'source_serpulo_planet_generator_allow_numbered_launch_result.allow_numbered_launch']


class C08SerpuloPlanetGeneratorAllowNumberedLaunchTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_allow_numbered_launch_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SerpuloPlanetGenerator.allowNumberedLaunch(Sector) (core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java) is one of the six
        # bundled methods of N2645 (batch C8-33,
        # C8-29 SLOT-B12, Tier B,
        # the mixed singles x6 bundle
        # bundles into one slice number: same frame style,
        # MIRROR java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
        #     public boolean allowNumberedLaunch(Sector s){
        #         return s.hasBase() && !s.isAttacked() && (s.info.bestCoreType.size >= 4 || s.isBeingPlayed() && state.rules.defaultTeam.cores().contains(b -> b.block.size >= 4));
        #     }
        # The N2645 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644).
        self.assertIn(
            'SerpuloPlanetGenerator.allowNumberedLaunch(Sector)',
            ledger['N2645']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2645']['source_symbols'])
        self.assertIn(
            'SourcePlanetGeneratorState.source_serpulo_planet_generator_allow_numbered_launch_state',
            ledger['N2645']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SerpuloPlanetGeneratorAllowNumberedLaunchProof',
            ledger['N2645']['runtime_proof'],
        )
        for name in ['test_c08_serpulo_planet_generator_allow_numbered_launch_registration', 'test_all_c08_serpulo_planet_generator_allow_numbered_launch_input_evidence_is_exact', 'test_serpulo_planet_generator_allow_numbered_launch_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_allow_numbered_launch']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2645']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_allow_numbered_launch_state'))
        self.assertTrue(ledger['N2645']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_allow_numbered_launch_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_allow_numbered_launch_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2645']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_allow_numbered_launch_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # SerpuloPlanetGenerator.allowNumberedLaunch(Sector) (SerpuloPlanetGenerator.java:91-92):
        #     public boolean allowNumberedLaunch(Sector s){
        #         return s.hasBase() && !s.isAttacked() && (s.info.bestCoreType.size >= 4 || s.isBeingPlayed() && state.rules.defaultTeam.cores().contains(b -> b.block.size >= 4));
        #     }
        # Frame: five precomputed inputs keep the Java
        # && / || structure and precedence (&& before
        # ||); the live cores() lookup becomes the
        # any_default_team_core_size_ge_4 bool. Callee
        # of A11.5 (allowLanding).
        for line in [
'static func source_serpulo_planet_generator_allow_numbered_launch_state(has_base: bool, is_attacked: bool, best_core_type_size: int, is_being_played: bool, any_default_team_core_size_ge_4: bool) -> Dictionary:',
'\treturn {"allow_numbered_launch": has_base and not is_attacked and (best_core_type_size >= 4 or (is_being_played and any_default_team_core_size_ge_4))}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: allowNumberedLaunch (Java 91) sits after isEmissive
        # (Java 87) and before allowLanding (Java 96) in the
        # SerpuloPlanetGenerator family.
        self.assertLess(
            state.index('static func source_serpulo_planet_generator_is_emissive_state('),
            state.index('static func source_serpulo_planet_generator_allow_numbered_launch_state('),
        )
        self.assertLess(
            state.index('static func source_serpulo_planet_generator_allow_numbered_launch_state('),
            state.index('static func source_serpulo_planet_generator_allow_landing_state('),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_allow_numbered_launch(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorAllowNumberedLaunchProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_ALLOW_NUMBERED_LAUNCH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
