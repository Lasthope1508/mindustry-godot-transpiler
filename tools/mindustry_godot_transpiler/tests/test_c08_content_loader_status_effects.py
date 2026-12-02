import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
STATUS_EFFECTS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderStatusEffectsProof.gd'

PROOF_KEYS = [
    'status_effects_returns_status_effects',
    'status_effects_uses_fixed_status_ordinal',
    'status_effects_returns_first_status_effect_by_id',
    'status_effects_returns_same_array',
    'status_effects_preserves_element_order',
    'status_effects_returns_seq_not_single_effect',
    'status_effects_returns_empty_seq_when_no_effects',
    'status_effects_returns_one_key_envelope',
]


class C08ContentLoaderStatusEffectsTests(unittest.TestCase):
    def test_c08_content_loader_status_effects_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2569']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_status_effects_state')
        # ContentLoader.statusEffects()
        # (ContentLoader.java:328-330) is a pure
        # delegate into getBy (N2558) with the type
        # ordinal fixed to 5 (status): `return
        # getBy(ContentType.status);` -- no logic
        # copied, no bounds-check, the Seq itself
        # is returned (the reference, not a copy).
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
        # deferred reserves it.
        self.assertEqual(
            ledger['N2569']['java_method'],
            'ContentLoader.statusEffects()',
        )
        self.assertEqual(
            ledger['N2569']['source_symbols'],
            [
                'source_content_loader_status_effects_state_input.content_map',
                'source_content_loader_status_effects_state_result.contents',
            ],
        )
        for name in ledger['N2569']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_status_effects_state'))
        self.assertEqual(ledger['N2569']['runtime_proof'], '/root/C08ContentLoaderStatusEffectsProof')
        self.assertEqual(
            ledger['N2569']['tests'],
            [
                'test_c08_content_loader_status_effects_registration',
                'test_all_c08_content_loader_status_effects_input_evidence_is_exact',
                'test_content_loader_status_effects_state',
                'test_reference_graph_and_actual_c08_content_loader_status_effects',
            ],
        )
        self.assertTrue(ledger['N2569']['deferred_exprs'])

    def test_all_c08_content_loader_status_effects_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2569']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_status_effects_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2569']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_status_effects_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.statusEffects()
        # (ContentLoader.java:328-330): a single
        # delegate -- `return
        # getBy(ContentType.status);` -- into
        # source_content_loader_get_by_state (N2558)
        # with the ordinal fixed to 5 (status); no
        # logic copied, no bounds-check, no copy.
        self.assertIn('static func source_content_loader_status_effects_state(content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_state(5, content_map)', registry_state)
        # Java order in the class: liquid(int) (312)
        # comes BEFORE statusEffects() (328), and
        # statusEffects() comes BEFORE unit(int)
        # (348), so the GD function lives after
        # source_content_loader_liquid_int_state
        # (N2562) and before
        # source_content_loader_unit_int_state
        # (N2563), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_liquid_int_state('),
            registry_state.index('static func source_content_loader_status_effects_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_status_effects_state('),
            registry_state.index('static func source_content_loader_unit_int_state('),
        )
        proof = STATUS_EFFECTS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_status_effects(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderStatusEffectsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_STATUS_EFFECTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
