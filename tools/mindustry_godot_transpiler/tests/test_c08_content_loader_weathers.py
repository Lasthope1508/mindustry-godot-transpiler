import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
WEATHERS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderWeathersProof.gd'

PROOF_KEYS = [
    'weathers_returns_weathers',
    'weathers_uses_fixed_weather_ordinal',
    'weathers_returns_first_weather_by_id',
    'weathers_returns_same_array',
    'weathers_preserves_element_order',
    'weathers_returns_seq_not_single_weather',
    'weathers_returns_empty_seq_when_no_weathers',
    'weathers_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public Seq<Weather> weathers(){',
    '        return getBy(ContentType.weather);',
    '    }',
]


class C08ContentLoaderWeathersTests(unittest.TestCase):
    def test_c08_content_loader_weathers_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentLoader.weathers()
        # (ContentLoader.java:364-366) is the second
        # of the four bundled methods of N2596
        # (C8-24 SLOT-A, the getBy plural family):
        #     public Seq<Weather> weathers(){
        #         return getBy(ContentType.weather);
        #     }
        # A pure delegate into getBy (N2558) with the
        # type ordinal fixed to 7 (weather): `return
        # getBy(ContentType.weather);` -- no logic
        # copied, no bounds-check, the Seq itself is
        # returned (the reference, not a copy). This
        # slice is CLEAN -- its body is 0-hit in the
        # ledger, no twin-register, no deferred
        # reserves it. The N2596 ledger entry is
        # shared by all four bundled methods, so this
        # test asserts its own method/symbols/proof
        # are present in the combined entry (combined
        # java_method, godot_owner and runtime_proof
        # use the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595).
        self.assertIn(
            'ContentLoader.weathers()',
            ledger['N2596']['java_method'],
        )
        self.assertIn(
            'source_content_loader_weathers_state_input.content_map',
            ledger['N2596']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_weathers_state_result.contents',
            ledger['N2596']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_loader_weathers_state',
            ledger['N2596']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentLoaderWeathersProof',
            ledger['N2596']['runtime_proof'],
        )
        for name in [
            'test_c08_content_loader_weathers_registration',
            'test_all_c08_content_loader_weathers_input_evidence_is_exact',
            'test_content_loader_weathers_state',
            'test_reference_graph_and_actual_c08_content_loader_weathers',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2596']['tests'])
        for symbol_name in [
            'source_content_loader_weathers_state_input.content_map',
            'source_content_loader_weathers_state_result.contents',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_weathers_state'))
        self.assertTrue(ledger['N2596']['deferred_exprs'])

    def test_all_c08_content_loader_weathers_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_content_loader_weathers_state_input.content_map',
            'source_content_loader_weathers_state_result.contents',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_weathers_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2596']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_weathers_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.weathers()
        # (ContentLoader.java:364-366): a single
        # delegate -- `return
        # getBy(ContentType.weather);` -- into
        # source_content_loader_get_by_state (N2558)
        # with the ordinal fixed to 7 (weather); no
        # logic copied, no bounds-check, no copy.
        self.assertIn('static func source_content_loader_weathers_state(content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_state(7, content_map)', registry_state)
        # Java order in the class: planet(String)
        # (360) comes BEFORE weathers() (364), and
        # weathers() comes BEFORE weather(String)
        # (368), so the GD function lives after
        # source_content_loader_planet_state (N2573)
        # and before
        # source_content_loader_weather_state (N2577),
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_planet_state('),
            registry_state.index('static func source_content_loader_weathers_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_weathers_state('),
            registry_state.index('static func source_content_loader_weather_state('),
        )
        proof = WEATHERS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_weathers(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderWeathersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_WEATHERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
