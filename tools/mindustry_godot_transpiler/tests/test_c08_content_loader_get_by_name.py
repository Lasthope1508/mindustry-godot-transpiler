import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_BY_NAME_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderGetByNameProof.gd'

PROOF_KEYS = [
    'get_by_name_null_name_returns_null',
    'get_by_name_null_map_returns_null',
    'get_by_name_block_fallback_applies',
    'get_by_name_non_block_no_fallback',
    'get_by_name_fallback_missing_keeps_name',
    'get_by_name_missing_name_returns_null',
    'get_by_name_returns_content_passthrough',
    'get_by_name_returns_one_key_envelope',
]


class C08ContentLoaderGetByNameTests(unittest.TestCase):
    def test_c08_content_loader_get_by_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2554']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_get_by_name_state')
        # ContentLoader.getByName(ContentType, String)
        # (ContentLoader.java:228-240) is a pure
        # lookup on the frame: the per-type
        # contentNameMap entry (a Dictionary
        # name -> content identifier, or null when
        # the per-type map is absent) plus the
        # static modContentNameMap fallback
        # (SaveFileReader.java:70) as precomputed
        # inputs. Null name returns null before
        # anything else; a null per-type map returns
        # null; the legacy-name fallback applies
        # ONLY for ContentType.block; a name absent
        # from the fallback keeps itself
        # (get(name, name)); a name absent from the
        # per-type map returns null. The whole class
        # ContentLoader was 0-hit in the ledger
        # before N2551, and this method is CLEAN --
        # no twin-register (the shared generic
        # guard literal `if(name == null) return
        # null;` also appears in N2331
        # SoundControl.findMusic, stored without
        # indentation -- a shared literal, not a
        # twin).
        self.assertEqual(
            ledger['N2554']['java_method'],
            'ContentLoader.getByName(ContentType, String)',
        )
        self.assertEqual(
            ledger['N2554']['source_symbols'],
            [
                'source_content_loader_get_by_name_state_input.type_ordinal',
                'source_content_loader_get_by_name_state_input.name',
                'source_content_loader_get_by_name_state_input.name_map',
                'source_content_loader_get_by_name_state_input.fallback_map',
                'source_content_loader_get_by_name_state_result.content',
            ],
        )
        for name in ledger['N2554']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_source'], ('core/src/mindustry/core/ContentLoader.java', 'core/src/mindustry/io/SaveFileReader.java'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_by_name_state'))
        self.assertEqual(ledger['N2554']['runtime_proof'], '/root/C08ContentLoaderGetByNameProof')
        self.assertEqual(
            ledger['N2554']['tests'],
            [
                'test_c08_content_loader_get_by_name_registration',
                'test_all_c08_content_loader_get_by_name_input_evidence_is_exact',
                'test_content_loader_get_by_name_state',
                'test_reference_graph_and_actual_c08_content_loader_get_by_name',
            ],
        )
        self.assertTrue(ledger['N2554']['deferred_exprs'])

    def test_all_c08_content_loader_get_by_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2554']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_get_by_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2554']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_get_by_name_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.getByName(ContentType, String)
        # (ContentLoader.java:228-240): null name
        # returns null before anything else; a null
        # per-type map returns null; the fallback
        # applies only when type == ContentType.block
        # (ordinal 1); get(name, name) keeps the
        # name when absent from the fallback; a name
        # absent from the per-type map returns null.
        self.assertIn('static func source_content_loader_get_by_name_state(type_ordinal: int, name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('if name == null:', registry_state)
        self.assertIn('if name_map == null:', registry_state)
        self.assertIn('if type_ordinal == 1:', registry_state)
        self.assertIn('name = fallback_map.get(name, name)', registry_state)
        self.assertIn('return {"content": name_map.get(name)}', registry_state)
        # Java order in the class: transformName
        # (184) comes BEFORE getByName (228), which
        # comes BEFORE getByID (242), so the GD
        # function lives between
        # source_content_loader_transform_name_state
        # (N2553) and
        # source_content_loader_get_by_id_state
        # (N2551), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_transform_name_state('),
            registry_state.index('static func source_content_loader_get_by_name_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_get_by_name_state('),
            registry_state.index('static func source_content_loader_get_by_id_state('),
        )
        proof = GET_BY_NAME_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_get_by_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderGetByNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_GET_BY_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
