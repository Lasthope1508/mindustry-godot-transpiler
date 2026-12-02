import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
STATUS_EFFECT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderStatusEffectProof.gd'

PROOF_KEYS = [
    'status_effect_normal_branch',
    'status_effect_null_name_is_null',
    'status_effect_null_map_is_null',
    'status_effect_no_block_fallback',
    'status_effect_fallback_missing_keeps_name',
    'status_effect_missing_name_is_null',
    'status_effect_returns_content_passthrough',
    'status_effect_returns_one_key_envelope',
]


class C08ContentLoaderStatusEffectTests(unittest.TestCase):
    def test_c08_content_loader_status_effect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2567']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_status_effect_state')
        # ContentLoader.statusEffect(String)
        # (ContentLoader.java:332-334) is a pure
        # delegate into getByName (N2554) with the
        # type fixed to ContentType.status (ordinal
        # 5): no logic is copied -- the null-name
        # guard, the null-map guard, the block-only
        # fallback and the map lookup all live in
        # the callee. This slice is CLEAN -- its
        # body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        # NO `_string` suffix: statusEffect has no
        # int overload (only one `statusEffect(`
        # in ContentLoader.java), unlike
        # item/unit/block/liquid.
        self.assertEqual(
            ledger['N2567']['java_method'],
            'ContentLoader.statusEffect(String)',
        )
        self.assertEqual(
            ledger['N2567']['source_symbols'],
            [
                'source_content_loader_status_effect_state_input.name',
                'source_content_loader_status_effect_state_input.name_map',
                'source_content_loader_status_effect_state_input.fallback_map',
                'source_content_loader_status_effect_state_result.content',
            ],
        )
        expected_sources = {
            'source_content_loader_status_effect_state_input.name': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_status_effect_state_input.name_map': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_status_effect_state_input.fallback_map': 'core/src/mindustry/io/SaveFileReader.java',
            'source_content_loader_status_effect_state_result.content': 'core/src/mindustry/core/ContentLoader.java',
        }
        for name in ledger['N2567']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], expected_sources[name])
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_status_effect_state'))
        self.assertEqual(ledger['N2567']['runtime_proof'], '/root/C08ContentLoaderStatusEffectProof')
        self.assertEqual(
            ledger['N2567']['tests'],
            [
                'test_c08_content_loader_status_effect_registration',
                'test_all_c08_content_loader_status_effect_input_evidence_is_exact',
                'test_content_loader_status_effect_state',
                'test_reference_graph_and_actual_c08_content_loader_status_effect',
            ],
        )
        self.assertTrue(ledger['N2567']['deferred_exprs'])

    def test_all_c08_content_loader_status_effect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2567']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_status_effect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2567']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_status_effect_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.statusEffect(String)
        # (ContentLoader.java:332-334): a one-line
        # delegate -- `return
        # getByName(ContentType.status, name);` --
        # into the N2554 callee with the type
        # ordinal fixed to 5 (status,
        # ContentType.java:16, the sixth declared
        # constant, item=0, block=1, mech_UNUSED=2,
        # bullet=3, liquid=4, status=5). NO logic
        # is copied: the null-name guard, the
        # null-map guard, the block-only fallback
        # and the map lookup all live in
        # source_content_loader_get_by_name_state.
        self.assertIn('static func source_content_loader_status_effect_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(5, name, name_map, fallback_map)', registry_state)
        # Java order in the class: liquid(int) (312)
        # comes BEFORE statusEffect(String) (332),
        # which comes BEFORE unit(int) (348), so the
        # GD function lives after
        # source_content_loader_liquid_int_state
        # (N2562) and before
        # source_content_loader_unit_int_state
        # (N2563), pinned by assertLess both ways.
        # (bullet(int) at 324 and statusEffects()
        # at 328 are not ported yet, so liquid(int)
        # is the nearest ported predecessor.)
        self.assertLess(
            registry_state.index('static func source_content_loader_liquid_int_state('),
            registry_state.index('static func source_content_loader_status_effect_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_status_effect_state('),
            registry_state.index('static func source_content_loader_unit_int_state('),
        )
        proof = STATUS_EFFECT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_status_effect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderStatusEffectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_STATUS_EFFECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
