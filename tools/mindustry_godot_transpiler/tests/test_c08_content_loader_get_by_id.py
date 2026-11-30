import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_BY_ID_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderGetByIdProof.gd'

PROOF_KEYS = [
    'get_by_id_normal_branch',
    'get_by_id_mapper_branch',
    'get_by_id_mapper_fallback_to_zero',
    'get_by_id_mapper_negative_is_null',
    'get_by_id_empty_mapper_falls_through',
    'get_by_id_null_mapper_entry_falls_through',
    'get_by_id_null_mapper_uses_normal_branch',
    'get_by_id_returns_one_key_envelope',
]


class C08ContentLoaderGetByIdTests(unittest.TestCase):
    def test_c08_content_loader_get_by_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2551']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_get_by_id_state')
        # ContentLoader.getByID(ContentType, int)
        # (ContentLoader.java:242-259) is a pure lookup
        # on the frame: contentMap and temporaryMapper
        # are arrays indexed by ContentType.ordinal(),
        # each entry an Array of content identifiers for
        # that type (the whole class ContentLoader is
        # 0-hit in the ledger, so this slice is CLEAN
        # -- no twin-register). The mapper branch fires
        # only when temporaryMapper != null AND
        # temporaryMapper[type] != null AND its length
        # != 0; inside it id < 0 -> null, but an id
        # past the length or a null element falls back
        # to contentMap[type].get(0) (default ID 0),
        # NOT null -- unlike the normal branch, where
        # id >= size or id < 0 -> null.
        self.assertEqual(
            ledger['N2551']['java_method'],
            'ContentLoader.getByID(ContentType, int)',
        )
        self.assertEqual(
            ledger['N2551']['source_symbols'],
            [
                'source_content_loader_get_by_id_state_input.type_ordinal',
                'source_content_loader_get_by_id_state_input.id',
                'source_content_loader_get_by_id_state_input.content_map',
                'source_content_loader_get_by_id_state_input.temporary_mapper',
                'source_content_loader_get_by_id_state_result.content',
            ],
        )
        for name in ledger['N2551']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_by_id_state'))
        self.assertEqual(ledger['N2551']['runtime_proof'], '/root/C08ContentLoaderGetByIdProof')
        self.assertEqual(
            ledger['N2551']['tests'],
            [
                'test_c08_content_loader_get_by_id_registration',
                'test_all_c08_content_loader_get_by_id_input_evidence_is_exact',
                'test_content_loader_get_by_id_state',
                'test_reference_graph_and_actual_c08_content_loader_get_by_id',
            ],
        )
        self.assertTrue(ledger['N2551']['deferred_exprs'])

    def test_all_c08_content_loader_get_by_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2551']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_by_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2551']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_get_by_id_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.getByID(ContentType, int)
        # (ContentLoader.java:242-259): the mapper
        # branch fires only when temporaryMapper !=
        # null AND temporaryMapper[type] != null AND
        # its length != 0; inside it id < 0 -> null,
        # but an id past the length or a null element
        # falls back to contentMap[type].get(0); the
        # normal branch returns null when id >= size
        # or id < 0, else the element itself
        # (passthrough, Java returns the reference).
        self.assertIn('static func source_content_loader_get_by_id_state(type_ordinal: int, id: int, content_map: Array, temporary_mapper) -> Dictionary:', registry_state)
        self.assertIn('if temporary_mapper != null and temporary_mapper[type_ordinal] != null and temporary_mapper[type_ordinal].size() != 0:', registry_state)
        self.assertIn('return {"content": content_map[type_ordinal][0]}', registry_state)
        self.assertIn('return {"content": contents[id]}', registry_state)
        # The content registry home: getByID lives
        # after TeamEntry.getContentType (N2493, the
        # registry precedent), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_team_entry_get_content_type_state('),
            registry_state.index('static func source_content_loader_get_by_id_state('),
        )
        proof = GET_BY_ID_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_get_by_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderGetByIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_GET_BY_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
