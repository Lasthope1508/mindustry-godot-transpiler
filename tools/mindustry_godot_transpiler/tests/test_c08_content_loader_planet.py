import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PLANET_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderPlanetProof.gd'

PROOF_KEYS = [
    'planet_normal_branch',
    'planet_null_name_is_null',
    'planet_null_map_is_null',
    'planet_no_block_fallback',
    'planet_fallback_missing_keeps_name',
    'planet_missing_name_is_null',
    'planet_returns_content_passthrough',
    'planet_returns_one_key_envelope',
]


class C08ContentLoaderPlanetTests(unittest.TestCase):
    def test_c08_content_loader_planet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2573']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_planet_state')
        # ContentLoader.planet(String)
        # (ContentLoader.java:360-362) is a pure
        # delegate into getByName (N2554) with the
        # type fixed to ContentType.planet (ordinal
        # 13): no logic is copied -- the null-name
        # guard, the null-map guard, the block-only
        # fallback and the map lookup all live in
        # the callee. This slice is CLEAN -- its
        # body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        # NO `_string` suffix: planet has NO
        # overload at all (only one `planet(` in
        # ContentLoader.java), unlike
        # item/unit/block/liquid. The plural
        # planets() (356-358, delegate into getBy)
        # is a different method and a later slot --
        # the registry prefix boundary matters both
        # ways: the key
        # source_content_loader_planet_state does
        # NOT match a planets_state key.
        self.assertEqual(
            ledger['N2573']['java_method'],
            'ContentLoader.planet(String)',
        )
        self.assertEqual(
            ledger['N2573']['source_symbols'],
            [
                'source_content_loader_planet_state_input.name',
                'source_content_loader_planet_state_input.name_map',
                'source_content_loader_planet_state_input.fallback_map',
                'source_content_loader_planet_state_result.content',
            ],
        )
        expected_sources = {
            'source_content_loader_planet_state_input.name': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_planet_state_input.name_map': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_planet_state_input.fallback_map': 'core/src/mindustry/io/SaveFileReader.java',
            'source_content_loader_planet_state_result.content': 'core/src/mindustry/core/ContentLoader.java',
        }
        for name in ledger['N2573']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], expected_sources[name])
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_planet_state'))
        self.assertEqual(ledger['N2573']['runtime_proof'], '/root/C08ContentLoaderPlanetProof')
        self.assertEqual(
            ledger['N2573']['tests'],
            [
                'test_c08_content_loader_planet_registration',
                'test_all_c08_content_loader_planet_input_evidence_is_exact',
                'test_content_loader_planet_state',
                'test_reference_graph_and_actual_c08_content_loader_planet',
            ],
        )
        self.assertTrue(ledger['N2573']['deferred_exprs'])

    def test_all_c08_content_loader_planet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2573']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_planet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2573']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_planet_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.planet(String)
        # (ContentLoader.java:360-362): a one-line
        # delegate -- `return
        # getByName(ContentType.planet, name);` --
        # into the N2554 callee with the type
        # ordinal fixed to 13 (planet,
        # ContentType.java declares item=0, block=1,
        # mech_UNUSED=2, bullet=3, liquid=4,
        # status=5, unit=6, weather=7,
        # effect_UNUSED=8, sector=9,
        # loadout_UNUSED=10, typeid_UNUSED=11,
        # error=12, planet=13, the fourteenth
        # declared constant). NO logic is copied:
        # the null-name guard, the null-map guard,
        # the block-only fallback and the map lookup
        # all live in
        # source_content_loader_get_by_name_state.
        self.assertIn('static func source_content_loader_planet_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(13, name, name_map, fallback_map)', registry_state)
        # Java order in the class: unit(int) (348)
        # comes BEFORE planet(String) (360), which
        # comes BEFORE unitStance(int) (376), so
        # the GD function lives after
        # source_content_loader_unit_int_state
        # (N2563) and before
        # source_content_loader_unit_stance_int_state
        # (N2568), pinned by assertLess both ways.
        # (planets() at 356 is not ported yet, so
        # unit(int) is the nearest ported
        # predecessor.)
        self.assertLess(
            registry_state.index('static func source_content_loader_unit_int_state('),
            registry_state.index('static func source_content_loader_planet_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_planet_state('),
            registry_state.index('static func source_content_loader_unit_stance_int_state('),
        )
        proof = PLANET_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_planet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderPlanetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_PLANET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
