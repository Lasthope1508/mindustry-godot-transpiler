import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PLANETS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderPlanetsProof.gd'

PROOF_KEYS = [
    'planets_returns_planets',
    'planets_uses_fixed_planet_ordinal',
    'planets_returns_first_planet_by_id',
    'planets_returns_same_array',
    'planets_preserves_element_order',
    'planets_returns_seq_not_single_planet',
    'planets_returns_empty_seq_when_no_planets',
    'planets_returns_one_key_envelope',
]


class C08ContentLoaderPlanetsTests(unittest.TestCase):
    def test_c08_content_loader_planets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2576']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_planets_state')
        # ContentLoader.planets()
        # (ContentLoader.java:356-358) is a pure
        # delegate into getBy (N2558) with the type
        # ordinal fixed to 13 (planet): `return
        # getBy(ContentType.planet);` -- no logic
        # copied, no bounds-check, the Seq itself
        # is returned (the reference, not a copy).
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
        # deferred reserves it.
        self.assertEqual(
            ledger['N2576']['java_method'],
            'ContentLoader.planets()',
        )
        self.assertEqual(
            ledger['N2576']['source_symbols'],
            [
                'source_content_loader_planets_state_input.content_map',
                'source_content_loader_planets_state_result.contents',
            ],
        )
        for name in ledger['N2576']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_planets_state'))
        self.assertEqual(ledger['N2576']['runtime_proof'], '/root/C08ContentLoaderPlanetsProof')
        self.assertEqual(
            ledger['N2576']['tests'],
            [
                'test_c08_content_loader_planets_registration',
                'test_all_c08_content_loader_planets_input_evidence_is_exact',
                'test_content_loader_planets_state',
                'test_reference_graph_and_actual_c08_content_loader_planets',
            ],
        )
        self.assertTrue(ledger['N2576']['deferred_exprs'])

    def test_all_c08_content_loader_planets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2576']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_planets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2576']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_planets_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.planets()
        # (ContentLoader.java:356-358): a single
        # delegate -- `return
        # getBy(ContentType.planet);` -- into
        # source_content_loader_get_by_state (N2558)
        # with the ordinal fixed to 13 (planet); no
        # logic copied, no bounds-check, no copy.
        self.assertIn('static func source_content_loader_planets_state(content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_state(13, content_map)', registry_state)
        # Java order in the class: unit(int) (348)
        # comes BEFORE planets() (356), and
        # planets() comes BEFORE planet(String)
        # (360), so the GD function lives after
        # source_content_loader_unit_int_state
        # (N2563) and before
        # source_content_loader_planet_state
        # (N2573), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_unit_int_state('),
            registry_state.index('static func source_content_loader_planets_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_planets_state('),
            registry_state.index('static func source_content_loader_planet_state('),
        )
        proof = PLANETS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_planets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderPlanetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_PLANETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
