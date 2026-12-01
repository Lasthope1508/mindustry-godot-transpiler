import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
LIQUID_INT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderLiquidIntProof.gd'

PROOF_KEYS = [
    'liquid_int_normal_branch',
    'liquid_int_mapper_branch',
    'liquid_int_mapper_fallback_to_zero',
    'liquid_int_mapper_negative_is_null',
    'liquid_int_empty_mapper_falls_through',
    'liquid_int_null_mapper_entry_falls_through',
    'liquid_int_null_mapper_uses_normal_branch',
    'liquid_int_returns_one_key_envelope',
]


class C08ContentLoaderLiquidIntTests(unittest.TestCase):
    def test_c08_content_loader_liquid_int_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2562']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_liquid_int_state')
        # ContentLoader.liquid(int)
        # (ContentLoader.java:312-314) is a pure
        # delegate into getByID (N2551) with the type
        # fixed to ContentType.liquid (ordinal 4): no
        # logic is copied -- the mapper activation
        # triple-condition, the fallback to
        # contentMap[4][0] (default ID 0) and the
        # negative-id null all live in the callee.
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
        # deferred reserves it. The `_int` suffix is
        # mandatory: liquid(String) (316-318) is a
        # different method delegating into getByName
        # (N2554) and was already ported, bundled,
        # inside N1999 (liquids() + liquid(String)).
        self.assertEqual(
            ledger['N2562']['java_method'],
            'ContentLoader.liquid(int)',
        )
        self.assertEqual(
            ledger['N2562']['source_symbols'],
            [
                'source_content_loader_liquid_int_state_input.id',
                'source_content_loader_liquid_int_state_input.content_map',
                'source_content_loader_liquid_int_state_input.temporary_mapper',
                'source_content_loader_liquid_int_state_result.content',
            ],
        )
        for name in ledger['N2562']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_liquid_int_state'))
        self.assertEqual(ledger['N2562']['runtime_proof'], '/root/C08ContentLoaderLiquidIntProof')
        self.assertEqual(
            ledger['N2562']['tests'],
            [
                'test_c08_content_loader_liquid_int_registration',
                'test_all_c08_content_loader_liquid_int_input_evidence_is_exact',
                'test_content_loader_liquid_int_state',
                'test_reference_graph_and_actual_c08_content_loader_liquid_int',
            ],
        )
        self.assertTrue(ledger['N2562']['deferred_exprs'])

    def test_all_c08_content_loader_liquid_int_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2562']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_liquid_int_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2562']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_liquid_int_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.liquid(int)
        # (ContentLoader.java:312-314): a one-line
        # delegate -- `return
        # getByID(ContentType.liquid, id);` -- into
        # the N2551 callee with the type ordinal
        # fixed to 4 (liquid, ContentType.java: the
        # fifth declared constant, item=0, block=1,
        # mech_UNUSED=2, bullet=3, liquid=4). NO
        # logic is copied: the mapper branch, the
        # fallback to contentMap[4][0] and the
        # negative-id null all live in
        # source_content_loader_get_by_id_state.
        self.assertIn('static func source_content_loader_liquid_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_id_state(4, id, content_map, temporary_mapper)', registry_state)
        # Java order in the class: block(int) (288)
        # comes BEFORE liquid(int) (312), so the GD
        # function lives after
        # source_content_loader_block_int_state
        # (N2559), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_block_int_state('),
            registry_state.index('static func source_content_loader_liquid_int_state('),
        )
        proof = LIQUID_INT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_liquid_int(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderLiquidIntProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_LIQUID_INT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
