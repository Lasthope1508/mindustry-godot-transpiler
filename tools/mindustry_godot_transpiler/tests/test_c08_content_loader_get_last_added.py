import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_LAST_ADDED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderGetLastAddedProof.gd'

PROOF_KEYS = [
    'get_last_added_returns_name',
    'get_last_added_returns_null',
    'get_last_added_returns_block_name',
    'get_last_added_returns_unit_name',
    'get_last_added_empty_string',
    'get_last_added_preserves_case',
    'get_last_added_returns_one_key_envelope',
    'get_last_added_value_is_string_or_null',
]

EXPECTED_EXPRS = [
    '    public @Nullable Content getLastAdded(){',
    '        return lastAdded;',
    'public class ContentLoader{',
]


class C08ContentLoaderGetLastAddedTests(unittest.TestCase):
    def test_c08_content_loader_get_last_added_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentLoader.getLastAdded()
        # (ContentLoader.java:161-163) is the first
        # of the five bundled methods of N2607
        # (C8-26 SLOT-A2, Tier A -- the ContentLoader
        # + Content leftovers):
        #     public @Nullable Content getLastAdded(){
        #         return lastAdded;
        #     }
        # on `public class ContentLoader`
        # (ContentLoader.java:27). The frame carries
        # the last-added content as its name String
        # or null (the C8-25 F18 design: lastAdded
        # @Nullable, ContentLoader.java:33). The
        # N2607 ledger entry is shared by all five
        # bundled methods, so this test asserts its
        # own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N2585/N2599).
        self.assertIn(
            'ContentLoader.getLastAdded()',
            ledger['N2607']['java_method'],
        )
        self.assertIn(
            'source_content_loader_get_last_added_state_input.last_added',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_get_last_added_state_result.last_added',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_loader_get_last_added_state',
            ledger['N2607']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentLoaderGetLastAddedProof',
            ledger['N2607']['runtime_proof'],
        )
        for name in [
            'test_c08_content_loader_get_last_added_registration',
            'test_all_c08_content_loader_get_last_added_input_evidence_is_exact',
            'test_content_loader_get_last_added_state',
            'test_reference_graph_and_actual_c08_content_loader_get_last_added',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2607']['tests'])
        for symbol_name in [
            'source_content_loader_get_last_added_state_input.last_added',
            'source_content_loader_get_last_added_state_result.last_added',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_last_added_state'))
        self.assertTrue(ledger['N2607']['deferred_exprs'])

    def test_all_c08_content_loader_get_last_added_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in [
            'source_content_loader_get_last_added_state_input.last_added',
            'source_content_loader_get_last_added_state_result.last_added',
        ]:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_last_added_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_get_last_added_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.getLastAdded()
        # (ContentLoader.java:161-163): a one-line
        # passthrough -- `return lastAdded;` -- the
        # frame carries the last-added content as
        # its name String or null (lastAdded
        # @Nullable, ContentLoader.java:33).
        self.assertIn('static func source_content_loader_get_last_added_state(last_added) -> Dictionary:', registry_state)
        self.assertIn('return {"last_added": last_added}', registry_state)
        # Java order in the class: getLastAdded
        # (161) comes BEFORE transformName (184),
        # so the GD function lives before
        # source_content_loader_transform_name_state,
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_get_last_added_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        proof = GET_LAST_ADDED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_get_last_added(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderGetLastAddedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_GET_LAST_ADDED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
