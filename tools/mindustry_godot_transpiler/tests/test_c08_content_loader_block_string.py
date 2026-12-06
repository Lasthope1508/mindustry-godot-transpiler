import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
BLOCK_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderBlockStringProof.gd'

PROOF_KEYS = [
    'block_string_normal_branch',
    'block_string_null_name_is_null',
    'block_string_null_map_is_null',
    'block_string_block_fallback_applies',
    'block_string_fallback_missing_keeps_name',
    'block_string_missing_name_is_null',
    'block_string_returns_content_passthrough',
    'block_string_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public Block block(String name){',
    '        return getByName(ContentType.block, name);',
    '    }',
]


class C08ContentLoaderBlockStringTests(unittest.TestCase):
    def test_c08_content_loader_block_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentLoader.block(String)
        # (ContentLoader.java:292-294) is the first
        # of the four bundled methods of N2597
        # (C8-24 SLOT-B, the getByName String
        # family): a pure delegate into getByName
        # (N2554) with the type ordinal fixed to 1
        # (block): `return
        # getByName(ContentType.block, name);` --
        # no logic copied, no bounds-check. This
        # slice is CLEAN -- its body is 0-hit in
        # the ledger, no twin-register, no
        # deferred reserves it. The N2597 ledger
        # entry is shared by all four bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the
        # "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596).
        self.assertIn(
            'ContentLoader.block(String)',
            ledger['N2597']['java_method'],
        )
        self.assertIn(
            'source_content_loader_block_string_state_input.name',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_block_string_state_input.name_map',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_block_string_state_input.fallback_map',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_block_string_state_result.content',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_loader_block_string_state',
            ledger['N2597']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentLoaderBlockStringProof',
            ledger['N2597']['runtime_proof'],
        )
        for name in [
            'test_c08_content_loader_block_string_registration',
            'test_all_c08_content_loader_block_string_input_evidence_is_exact',
            'test_content_loader_block_string_state',
            'test_reference_graph_and_actual_c08_content_loader_block_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2597']['tests'])
        for symbol_name in [
            'source_content_loader_block_string_state_input.name',
            'source_content_loader_block_string_state_input.name_map',
            'source_content_loader_block_string_state_input.fallback_map',
            'source_content_loader_block_string_state_result.content',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                expected_source = 'core/src/mindustry/io/SaveFileReader.java' if symbol_name.endswith('.fallback_map') else 'core/src/mindustry/core/ContentLoader.java'
                self.assertEqual(symbol['java_source'], expected_source)
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_block_string_state'))
        self.assertTrue(ledger['N2597']['deferred_exprs'])

    def test_all_c08_content_loader_block_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_content_loader_block_string_state_input.name',
            'source_content_loader_block_string_state_input.name_map',
            'source_content_loader_block_string_state_input.fallback_map',
            'source_content_loader_block_string_state_result.content',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_block_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2597']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_block_string_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.block(String)
        # (ContentLoader.java:292-294): a single
        # delegate -- `return
        # getByName(ContentType.block, name);` --
        # into source_content_loader_get_by_name_state
        # (N2554) with the ordinal fixed to 1
        # (block); no logic copied. TRAP (the ONLY
        # delegate the block-only fallback applies
        # to): the callee remaps the name through
        # the legacy-name table BEFORE the lookup
        # when the type is block -- "water" becomes
        # "shallow-water", "craters" becomes
        # "crater-stone"; a name absent from the
        # table keeps itself. TRAP (sibling):
        # block(int) (288) is a DIFFERENT method
        # delegating into getByID (N2551) -- the
        # `_string` suffix is mandatory.
        self.assertIn('static func source_content_loader_block_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(1, name, name_map, fallback_map)', registry_state)
        # Java order in the class: block(int) (288)
        # comes BEFORE block(String) (292), which
        # comes BEFORE item(String) (304), so the
        # GD function lives after
        # source_content_loader_block_int_state
        # (N2559) and before
        # source_content_loader_item_string_state
        # (N2564), pinned by assertLess both ways.
        self.assertLess(
            registry_state.index('static func source_content_loader_block_int_state('),
            registry_state.index('static func source_content_loader_block_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_block_string_state('),
            registry_state.index('static func source_content_loader_item_string_state('),
        )
        proof = BLOCK_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_block_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderBlockStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_BLOCK_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
