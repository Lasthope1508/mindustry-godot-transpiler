import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
ITEM_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderItemStringProof.gd'

PROOF_KEYS = [
    'item_string_normal_branch',
    'item_string_null_name_is_null',
    'item_string_null_map_is_null',
    'item_string_no_block_fallback',
    'item_string_fallback_missing_keeps_name',
    'item_string_missing_name_is_null',
    'item_string_returns_content_passthrough',
    'item_string_returns_one_key_envelope',
]


class C08ContentLoaderItemStringTests(unittest.TestCase):
    def test_c08_content_loader_item_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2564']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_item_string_state')
        # ContentLoader.item(String)
        # (ContentLoader.java:304-306) is a pure
        # delegate into getByName (N2554) with the
        # type fixed to ContentType.item (ordinal 0):
        # no logic is copied -- the null-name guard,
        # the null-map guard, the block-only fallback
        # and the map lookup all live in the callee.
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
        # deferred reserves it. The `_string` suffix
        # is mandatory: item(int) (300-302) is a
        # different method delegating into getByID
        # (N2551) and is TWIN-PENDING via N1468 --
        # item(String) is clean independently of it
        # (N1468 quotes only the decls of items() /
        # item(int), never item(String)'s decl or
        # return).
        self.assertEqual(
            ledger['N2564']['java_method'],
            'ContentLoader.item(String)',
        )
        self.assertEqual(
            ledger['N2564']['source_symbols'],
            [
                'source_content_loader_item_string_state_input.name',
                'source_content_loader_item_string_state_input.name_map',
                'source_content_loader_item_string_state_input.fallback_map',
                'source_content_loader_item_string_state_result.content',
            ],
        )
        expected_sources = {
            'source_content_loader_item_string_state_input.name': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_item_string_state_input.name_map': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_item_string_state_input.fallback_map': 'core/src/mindustry/io/SaveFileReader.java',
            'source_content_loader_item_string_state_result.content': 'core/src/mindustry/core/ContentLoader.java',
        }
        for name in ledger['N2564']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], expected_sources[name])
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_item_string_state'))
        self.assertEqual(ledger['N2564']['runtime_proof'], '/root/C08ContentLoaderItemStringProof')
        self.assertEqual(
            ledger['N2564']['tests'],
            [
                'test_c08_content_loader_item_string_registration',
                'test_all_c08_content_loader_item_string_input_evidence_is_exact',
                'test_content_loader_item_string_state',
                'test_reference_graph_and_actual_c08_content_loader_item_string',
            ],
        )
        self.assertTrue(ledger['N2564']['deferred_exprs'])

    def test_all_c08_content_loader_item_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2564']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_item_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2564']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_item_string_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.item(String)
        # (ContentLoader.java:304-306): a one-line
        # delegate -- `return
        # getByName(ContentType.item, name);` -- into
        # the N2554 callee with the type ordinal
        # fixed to 0 (item, ContentType.java: the
        # first declared constant, item=0, block=1,
        # mech_UNUSED=2, bullet=3, liquid=4,
        # status=5, unit=6). NO logic is copied: the
        # null-name guard, the null-map guard, the
        # block-only fallback and the map lookup all
        # live in
        # source_content_loader_get_by_name_state.
        self.assertIn('static func source_content_loader_item_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(0, name, name_map, fallback_map)', registry_state)
        # Java order in the class: block(int) (288)
        # comes BEFORE item(String) (304), which
        # comes BEFORE liquid(int) (312), so the GD
        # function lives after
        # source_content_loader_block_int_state
        # (N2559) and before
        # source_content_loader_liquid_int_state
        # (N2562), pinned by assertLess both ways.
        # (block(String) at 292 is not ported yet,
        # so block(int) is the nearest ported
        # predecessor.)
        self.assertLess(
            registry_state.index('static func source_content_loader_block_int_state('),
            registry_state.index('static func source_content_loader_item_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_item_string_state('),
            registry_state.index('static func source_content_loader_liquid_int_state('),
        )
        proof = ITEM_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_item_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderItemStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_ITEM_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
