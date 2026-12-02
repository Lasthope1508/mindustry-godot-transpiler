import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
BLOCKS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderBlocksProof.gd'

PROOF_KEYS = [
    'blocks_returns_blocks',
    'blocks_uses_fixed_block_ordinal',
    'blocks_returns_first_block_by_id',
    'blocks_returns_same_array',
    'blocks_preserves_element_order',
    'blocks_returns_seq_not_single_block',
    'blocks_returns_empty_seq_when_no_blocks',
    'blocks_returns_one_key_envelope',
]


class C08ContentLoaderBlocksTests(unittest.TestCase):
    def test_c08_content_loader_blocks_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2566']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_blocks_state')
        # ContentLoader.blocks()
        # (ContentLoader.java:284-286) is a pure
        # delegate into getBy (N2558) with the type
        # ordinal fixed to 1 (block): `return
        # getBy(ContentType.block);` -- no logic
        # copied, no bounds-check, the Seq itself
        # is returned (the reference, not a copy).
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
        # deferred reserves it.
        self.assertEqual(
            ledger['N2566']['java_method'],
            'ContentLoader.blocks()',
        )
        self.assertEqual(
            ledger['N2566']['source_symbols'],
            [
                'source_content_loader_blocks_state_input.content_map',
                'source_content_loader_blocks_state_result.contents',
            ],
        )
        for name in ledger['N2566']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_blocks_state'))
        self.assertEqual(ledger['N2566']['runtime_proof'], '/root/C08ContentLoaderBlocksProof')
        self.assertEqual(
            ledger['N2566']['tests'],
            [
                'test_c08_content_loader_blocks_registration',
                'test_all_c08_content_loader_blocks_input_evidence_is_exact',
                'test_content_loader_blocks_state',
                'test_reference_graph_and_actual_c08_content_loader_blocks',
            ],
        )
        self.assertTrue(ledger['N2566']['deferred_exprs'])

    def test_all_c08_content_loader_blocks_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2566']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_blocks_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2566']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_blocks_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.blocks()
        # (ContentLoader.java:284-286): a single
        # delegate -- `return
        # getBy(ContentType.block);` -- into
        # source_content_loader_get_by_state (N2558)
        # with the ordinal fixed to 1 (block); no
        # logic copied, no bounds-check, no copy.
        self.assertIn('static func source_content_loader_blocks_state(content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_state(1, content_map)', registry_state)
        # Java order in the class: getNamesBy (265)
        # comes BEFORE blocks() (284), and blocks()
        # comes BEFORE block(int) (288), so the GD
        # function lives after
        # source_content_loader_get_names_by_state
        # (N2560) and before
        # source_content_loader_block_int_state
        # (N2559), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_get_names_by_state('),
            registry_state.index('static func source_content_loader_blocks_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_blocks_state('),
            registry_state.index('static func source_content_loader_block_int_state('),
        )
        proof = BLOCKS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_blocks(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderBlocksProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_BLOCKS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
