import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
IS_ON_PLANET_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentIsOnPlanetProof.gd'

# UnlockableContent.isOnPlanet(Planet)
# (UnlockableContent.java:132-134) is a pure
# four-way OR over precomputed bools: the
# planet is null, the planet is the sun
# singleton, the shownPlanets set is empty, or
# the set contains the planet. The proof pins
# every disjunct making the result true, the
# all-false frame making it false, the real
# TYPE_BOOL result and the one-key envelope.
PROOF_KEYS = [
    'is_on_planet_absent_planet_true',
    'is_on_planet_sun_true',
    'is_on_planet_empty_shown_true',
    'is_on_planet_contains_true',
    'is_on_planet_no_disjunct_false',
    'is_on_planet_returns_bool_not_int',
    'is_on_planet_deterministic',
    'is_on_planet_envelope_one_key',
]

EXPECTED_EXPRS = [
    '    public boolean isOnPlanet(@Nullable Planet planet){',
    '        return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);',
    'public abstract class UnlockableContent extends MappableContent{',
]

INPUT_SYMBOLS = [
    'source_unlockable_content_is_on_planet_state_input.planet_present',
    'source_unlockable_content_is_on_planet_state_input.planet_is_sun',
    'source_unlockable_content_is_on_planet_state_input.shown_planets_empty',
    'source_unlockable_content_is_on_planet_state_input.shown_planets_contains_planet',
    'source_unlockable_content_is_on_planet_state_result.is_on_planet',
]


class C08UnlockableContentIsOnPlanetTests(unittest.TestCase):
    def test_c08_unlockable_content_is_on_planet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnlockableContent.isOnPlanet(Planet)
        # (UnlockableContent.java:132-134) is the
        # second of the four bundled methods of
        # N2605 (C8-25 BACKUP-E, the
        # UnlockableContent quad):
        #     public boolean isOnPlanet(@Nullable Planet planet){
        #         return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);
        #     }
        # on `public abstract class
        # UnlockableContent extends MappableContent`
        # (UnlockableContent.java:25). Four input
        # symbols (planet presence, the sun-singleton
        # test, the shownPlanets emptiness and the
        # shownPlanets containment -- all precomputed
        # bools) + one result symbol (is_on_planet).
        # The registry key
        # block_environment_buildable.is_on_planet_value
        # is an INPUT consumer of another slice
        # (Block), NOT a port of this method -- the
        # source_unlockable_content_is_on_planet
        # prefix is 0-hit before this slice. The
        # N2605 ledger entry is shared by all four
        # bundled methods, so this test asserts its
        # own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604).
        self.assertIn(
            'UnlockableContent.isOnPlanet(Planet)',
            ledger['N2605']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2605']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unlockable_content_is_on_planet_state',
            ledger['N2605']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnlockableContentIsOnPlanetProof',
            ledger['N2605']['runtime_proof'],
        )
        for name in [
            'test_c08_unlockable_content_is_on_planet_registration',
            'test_all_c08_unlockable_content_is_on_planet_input_evidence_is_exact',
            'test_unlockable_content_is_on_planet_state',
            'test_reference_graph_and_actual_c08_unlockable_content_is_on_planet',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2605']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_is_on_planet_state'))
        self.assertTrue(ledger['N2605']['deferred_exprs'])

    def test_all_c08_unlockable_content_is_on_planet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_is_on_planet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2605']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_is_on_planet_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # UnlockableContent.isOnPlanet(Planet)
        # (UnlockableContent.java:132-134) is a
        # four-way OR: no planet (null), the sun
        # singleton (Planets.sun, Planets.java:29),
        # an empty shownPlanets set
        # (UnlockableContent.java:57), or the set
        # containing the planet. The frame carries
        # all four tests precomputed as bools --
        # never the live Planet or ObjectSet. This
        # slice ports ONLY isOnPlanet of the quad
        # here: it does NOT touch isBanned()
        # (UnlockableContent.java:128-130, the
        # first N2605 method) or isHidden() /
        # logicVisible() (the third/fourth).
        self.assertIn('static func source_unlockable_content_is_on_planet_state(planet_present: bool, planet_is_sun: bool, shown_planets_empty: bool, shown_planets_contains_planet: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"is_on_planet": not planet_present or planet_is_sun or shown_planets_empty or shown_planets_contains_planet}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: the four N2605 functions sit
        # right after the N2583 isHidden family
        # (after source_planet_is_hidden_state) in
        # Java order isBanned -> isOnPlanet ->
        # isHidden -> logicVisible, before the
        # N2584 toString family.
        self.assertLess(
            registry_state.index('static func source_unlockable_content_is_banned_state('),
            registry_state.index('static func source_unlockable_content_is_on_planet_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unlockable_content_is_on_planet_state('),
            registry_state.index('static func source_unlockable_content_is_hidden_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): each disjunct alone makes the
        # result true, the all-false frame makes it
        # false, the value is a real bool (not int
        # 1), and repeated calls agree.
        proof = IS_ON_PLANET_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_is_on_planet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentIsOnPlanetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_IS_ON_PLANET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
