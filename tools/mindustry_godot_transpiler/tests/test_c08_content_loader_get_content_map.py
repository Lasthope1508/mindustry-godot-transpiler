import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_CONTENT_MAP_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderGetContentMapProof.gd'

PROOF_KEYS = [
    'get_content_map_returns_frame',
    'get_content_map_returns_one_key_envelope',
    'get_content_map_empty_array',
    'get_content_map_alias_mutation',
    'get_content_map_preserves_order',
    'get_content_map_nested_arrays',
    'get_content_map_size',
    'get_content_map_first_entry',
]

EXPECTED_EXPRS = [
    '    public Seq<Content>[] getContentMap(){',
    '        return contentMap;',
    'public class ContentLoader{',
]


class C08ContentLoaderGetContentMapTests(unittest.TestCase):
    def test_c08_content_loader_get_content_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentLoader.getContentMap()
        # (ContentLoader.java:218-220) is the
        # second of the five bundled methods of
        # N2607 (C8-26 SLOT-A2, Tier A -- the
        # ContentLoader + Content leftovers):
        #     public Seq<Content>[] getContentMap(){
        #         return contentMap;
        #     }
        # on `public class ContentLoader`
        # (ContentLoader.java:27). The frame carries
        # the whole contentMap as a precomputed
        # flattened Array (Seq<Content>[] at
        # ContentLoader.java:29). The N2607 ledger
        # entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N2585/N2599).
        self.assertIn(
            'ContentLoader.getContentMap()',
            ledger['N2607']['java_method'],
        )
        self.assertIn(
            'source_content_loader_get_content_map_state_input.content_map',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_get_content_map_state_result.content_map',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_loader_get_content_map_state',
            ledger['N2607']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentLoaderGetContentMapProof',
            ledger['N2607']['runtime_proof'],
        )
        for name in [
            'test_c08_content_loader_get_content_map_registration',
            'test_all_c08_content_loader_get_content_map_input_evidence_is_exact',
            'test_content_loader_get_content_map_state',
            'test_reference_graph_and_actual_c08_content_loader_get_content_map',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2607']['tests'])
        for symbol_name in [
            'source_content_loader_get_content_map_state_input.content_map',
            'source_content_loader_get_content_map_state_result.content_map',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_content_map_state'))
        self.assertTrue(ledger['N2607']['deferred_exprs'])

    def test_all_c08_content_loader_get_content_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in [
            'source_content_loader_get_content_map_state_input.content_map',
            'source_content_loader_get_content_map_state_result.content_map',
        ]:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_content_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_get_content_map_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.getContentMap()
        # (ContentLoader.java:218-220): a one-line
        # passthrough -- `return contentMap;` --
        # the frame carries the whole contentMap
        # (Seq<Content>[] at ContentLoader.java:29)
        # as a precomputed flattened Array. Java
        # returns the reference, not a copy, so the
        # GD function returns the input Array
        # itself (alias -- mutating it mutates the
        # frame, the N2558 getBy precedent).
        self.assertIn('static func source_content_loader_get_content_map_state(content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return {"content_map": content_map}', registry_state)
        # Java order in the class: byName (214)
        # comes BEFORE getContentMap (218), which
        # comes BEFORE getByName (228), so the GD
        # function lives between
        # source_content_loader_by_name_state and
        # source_content_loader_get_by_name_state,
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_by_name_state('),
            registry_state.index('static func source_content_loader_get_content_map_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_get_content_map_state('),
            registry_state.index('static func source_content_loader_get_by_name_state('),
        )
        proof = GET_CONTENT_MAP_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_get_content_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderGetContentMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_GET_CONTENT_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
