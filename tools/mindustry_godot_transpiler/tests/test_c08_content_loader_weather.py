import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
WEATHER_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderWeatherProof.gd'

PROOF_KEYS = [
    'weather_normal_branch',
    'weather_null_name_is_null',
    'weather_null_map_is_null',
    'weather_no_block_fallback',
    'weather_fallback_missing_keeps_name',
    'weather_missing_name_is_null',
    'weather_returns_content_passthrough',
    'weather_returns_one_key_envelope',
]


class C08ContentLoaderWeatherTests(unittest.TestCase):
    def test_c08_content_loader_weather_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2577']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_weather_state')
        # ContentLoader.weather(String)
        # (ContentLoader.java:368-370) is a pure
        # delegate into getByName (N2554) with the
        # type fixed to ContentType.weather (ordinal
        # 7): no logic is copied -- the null-name
        # guard, the null-map guard, the block-only
        # fallback and the map lookup all live in
        # the callee. This slice is CLEAN -- its
        # body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        # NO `_string` suffix: weather has NO
        # overload at all (only one `weather(` in
        # ContentLoader.java), unlike
        # item/unit/block/liquid. The plural
        # weathers() (364-366, delegate into getBy)
        # is a different method and a later slot --
        # the registry prefix boundary matters both
        # ways: the key
        # source_content_loader_weather_state does
        # NOT match a weathers_state key.
        self.assertEqual(
            ledger['N2577']['java_method'],
            'ContentLoader.weather(String)',
        )
        self.assertEqual(
            ledger['N2577']['source_symbols'],
            [
                'source_content_loader_weather_state_input.name',
                'source_content_loader_weather_state_input.name_map',
                'source_content_loader_weather_state_input.fallback_map',
                'source_content_loader_weather_state_result.content',
            ],
        )
        expected_sources = {
            'source_content_loader_weather_state_input.name': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_weather_state_input.name_map': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_weather_state_input.fallback_map': 'core/src/mindustry/io/SaveFileReader.java',
            'source_content_loader_weather_state_result.content': 'core/src/mindustry/core/ContentLoader.java',
        }
        for name in ledger['N2577']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], expected_sources[name])
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_weather_state'))
        self.assertEqual(ledger['N2577']['runtime_proof'], '/root/C08ContentLoaderWeatherProof')
        self.assertEqual(
            ledger['N2577']['tests'],
            [
                'test_c08_content_loader_weather_registration',
                'test_all_c08_content_loader_weather_input_evidence_is_exact',
                'test_content_loader_weather_state',
                'test_reference_graph_and_actual_c08_content_loader_weather',
            ],
        )
        self.assertTrue(ledger['N2577']['deferred_exprs'])

    def test_all_c08_content_loader_weather_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2577']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_weather_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2577']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_weather_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.weather(String)
        # (ContentLoader.java:368-370): a one-line
        # delegate -- `return
        # getByName(ContentType.weather, name);` --
        # into the N2554 callee with the type
        # ordinal fixed to 7 (weather,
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
        self.assertIn('static func source_content_loader_weather_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(7, name, name_map, fallback_map)', registry_state)
        # Java order in the class: planet(String)
        # (360) comes BEFORE weather(String) (368),
        # which comes BEFORE unitStance(int) (376),
        # so the GD function lives after
        # source_content_loader_planet_state
        # (N2573) and before
        # source_content_loader_unit_stance_int_state
        # (N2568), pinned by assertLess both ways.
        # (planets() at 356 is ported as N2576 and
        # weathers() at 364 is not ported yet, so
        # planet(String) is the nearest ported
        # predecessor.)
        self.assertLess(
            registry_state.index('static func source_content_loader_planet_state('),
            registry_state.index('static func source_content_loader_weather_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_weather_state('),
            registry_state.index('static func source_content_loader_unit_stance_int_state('),
        )
        proof = WEATHER_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_weather(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderWeatherProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_WEATHER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
