import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_NAMES_BY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderGetNamesByProof.gd'

PROOF_KEYS = [
    'get_names_by_returns_items',
    'get_names_by_returns_blocks',
    'get_names_by_returns_liquid',
    'get_names_by_returns_units',
    'get_names_by_returns_null_map',
    'get_names_by_returns_same_dictionary',
    'get_names_by_preserves_entries',
    'get_names_by_returns_one_key_envelope',
]


class C08ContentLoaderGetNamesByTests(unittest.TestCase):
    def test_c08_content_loader_get_names_by_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2560']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_get_names_by_state')
        # ContentLoader.getNamesBy(ContentType)
        # (ContentLoader.java:265-267) is a pure
        # passthrough on the frame: contentNameMap is
        # an array indexed by ContentType.ordinal(),
        # each entry the ObjectMap of content names
        # for that type. No bounds-check on the
        # ordinal (an out-of-range ordinal is a Java
        # ArrayIndexOutOfBounds, not null), the
        # ObjectMap itself is returned -- the
        # reference, not a copy -- so the frame
        # returns the input Dictionary as-is, and a
        # per-type slot may be null (the array is
        # allocated in the ctor but a slot stays null
        # until that type is loaded -- getByName
        # guards it in N2554). This slice is CLEAN --
        # its body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        self.assertEqual(
            ledger['N2560']['java_method'],
            'ContentLoader.getNamesBy(ContentType)',
        )
        self.assertEqual(
            ledger['N2560']['source_symbols'],
            [
                'source_content_loader_get_names_by_state_input.type_ordinal',
                'source_content_loader_get_names_by_state_input.content_name_map',
                'source_content_loader_get_names_by_state_result.names',
            ],
        )
        for name in ledger['N2560']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_names_by_state'))
        self.assertEqual(ledger['N2560']['runtime_proof'], '/root/C08ContentLoaderGetNamesByProof')
        self.assertEqual(
            ledger['N2560']['tests'],
            [
                'test_c08_content_loader_get_names_by_registration',
                'test_all_c08_content_loader_get_names_by_input_evidence_is_exact',
                'test_content_loader_get_names_by_state',
                'test_reference_graph_and_actual_c08_content_loader_get_names_by',
            ],
        )
        self.assertTrue(ledger['N2560']['deferred_exprs'])

    def test_all_c08_content_loader_get_names_by_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2560']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_names_by_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2560']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_get_names_by_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.getNamesBy(ContentType)
        # (ContentLoader.java:265-267): a single
        # passthrough -- `return
        # (ObjectMap<String, T>)
        # contentNameMap[type.ordinal()];` -- no
        # bounds-check, no copy; the frame returns
        # the input Dictionary for that ordinal
        # as-is, or null when the slot is null.
        self.assertIn('static func source_content_loader_get_names_by_state(type_ordinal: int, content_name_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return {"names": content_name_map[type_ordinal]}', registry_state)
        # Java order in the class: getBy (261)
        # comes BEFORE getNamesBy (265), which
        # comes BEFORE block(int) (288), so the GD
        # function lives after
        # source_content_loader_get_by_state
        # (N2558) and before
        # source_content_loader_block_int_state
        # (N2559), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_get_by_state('),
            registry_state.index('static func source_content_loader_get_names_by_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_get_names_by_state('),
            registry_state.index('static func source_content_loader_block_int_state('),
        )
        proof = GET_NAMES_BY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_get_names_by(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderGetNamesByProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_GET_NAMES_BY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
