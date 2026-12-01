import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_BY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderGetByProof.gd'

PROOF_KEYS = [
    'get_by_returns_items',
    'get_by_returns_blocks',
    'get_by_returns_liquid',
    'get_by_returns_units',
    'get_by_returns_empty_seq',
    'get_by_returns_same_array',
    'get_by_preserves_element_order',
    'get_by_returns_one_key_envelope',
]


class C08ContentLoaderGetByTests(unittest.TestCase):
    def test_c08_content_loader_get_by_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2558']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_get_by_state')
        # ContentLoader.getBy(ContentType)
        # (ContentLoader.java:261-263) is a pure
        # passthrough on the frame: contentMap is an
        # array indexed by ContentType.ordinal(),
        # each entry the Seq of content identifiers
        # for that type. No bounds-check on the
        # ordinal (an out-of-range ordinal is a Java
        # ArrayIndexOutOfBounds, not null), and the
        # Seq itself is returned -- the reference,
        # not a copy -- so the frame returns the
        # input Array as-is. This slice is CLEAN --
        # its body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        self.assertEqual(
            ledger['N2558']['java_method'],
            'ContentLoader.getBy(ContentType)',
        )
        self.assertEqual(
            ledger['N2558']['source_symbols'],
            [
                'source_content_loader_get_by_state_input.type_ordinal',
                'source_content_loader_get_by_state_input.content_map',
                'source_content_loader_get_by_state_result.contents',
            ],
        )
        for name in ledger['N2558']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_by_state'))
        self.assertEqual(ledger['N2558']['runtime_proof'], '/root/C08ContentLoaderGetByProof')
        self.assertEqual(
            ledger['N2558']['tests'],
            [
                'test_c08_content_loader_get_by_registration',
                'test_all_c08_content_loader_get_by_input_evidence_is_exact',
                'test_content_loader_get_by_state',
                'test_reference_graph_and_actual_c08_content_loader_get_by',
            ],
        )
        self.assertTrue(ledger['N2558']['deferred_exprs'])

    def test_all_c08_content_loader_get_by_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2558']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_by_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2558']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_get_by_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.getBy(ContentType)
        # (ContentLoader.java:261-263): a single
        # passthrough -- `return
        # (Seq<T>)contentMap[type.ordinal()];` --
        # no bounds-check, no copy; the frame
        # returns the input Array for that ordinal
        # as-is.
        self.assertIn('static func source_content_loader_get_by_state(type_ordinal: int, content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return {"contents": content_map[type_ordinal]}', registry_state)
        # Java order in the class: getByID (242)
        # comes BEFORE getBy (261), so the GD
        # function lives after
        # source_content_loader_get_by_id_state
        # (N2551), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_get_by_id_state('),
            registry_state.index('static func source_content_loader_get_by_state('),
        )
        proof = GET_BY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_get_by(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderGetByProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_GET_BY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
