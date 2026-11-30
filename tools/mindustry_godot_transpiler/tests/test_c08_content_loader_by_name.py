import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
BY_NAME_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderByNameProof.gd'

PROOF_KEYS = [
    'by_name_null_name_returns_null',
    'by_name_missing_name_returns_null',
    'by_name_returns_content_passthrough',
    'by_name_returns_one_key_envelope',
    'by_name_no_block_fallback',
    'by_name_last_registration_wins',
    'by_name_cross_type_lookup',
    'by_name_empty_name_returns_null',
]


class C08ContentLoaderByNameTests(unittest.TestCase):
    def test_c08_content_loader_by_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2555']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_by_name_state')
        # ContentLoader.byName(String)
        # (ContentLoader.java:214-216) is a pure
        # lookup on the frame: the global nameMap
        # (a Dictionary name -> content identifier,
        # every content type in one map) as the
        # single precomputed input. No null-check
        # on the name, no block fallback, no type
        # distinction -- `nameMap.get(name)` returns
        # null when the name is absent (ObjectMap.get
        # default, and no null key is ever put).
        # The Java docstring warns the method "can
        # be unreliable": it makes no attempt to
        # resolve name conflicts -- the last
        # registered content with a name wins
        # (ContentLoader.java:206, nameMap.put
        # overwrites), and that is a property of
        # the precomputed frame, not of this
        # function. This method is CLEAN -- its
        # body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        self.assertEqual(
            ledger['N2555']['java_method'],
            'ContentLoader.byName(String)',
        )
        self.assertEqual(
            ledger['N2555']['source_symbols'],
            [
                'source_content_loader_by_name_state_input.name',
                'source_content_loader_by_name_state_input.name_map',
                'source_content_loader_by_name_state_result.content',
            ],
        )
        for name in ledger['N2555']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_by_name_state'))
        self.assertEqual(ledger['N2555']['runtime_proof'], '/root/C08ContentLoaderByNameProof')
        self.assertEqual(
            ledger['N2555']['tests'],
            [
                'test_c08_content_loader_by_name_registration',
                'test_all_c08_content_loader_by_name_input_evidence_is_exact',
                'test_content_loader_by_name_state',
                'test_reference_graph_and_actual_c08_content_loader_by_name',
            ],
        )
        self.assertTrue(ledger['N2555']['deferred_exprs'])

    def test_all_c08_content_loader_by_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2555']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_by_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2555']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_by_name_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.byName(String)
        # (ContentLoader.java:214-216): a single
        # global lookup -- `return
        # nameMap.get(name);` -- no null-check, no
        # block fallback, no type distinction.
        self.assertIn('static func source_content_loader_by_name_state(name, name_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return {"content": name_map.get(name)}', registry_state)
        # Java order in the class: transformName
        # (184) comes BEFORE byName (214), which
        # comes BEFORE getByName (228), so the GD
        # function lives between
        # source_content_loader_transform_name_state
        # (N2553) and
        # source_content_loader_get_by_name_state
        # (N2554), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_transform_name_state('),
            registry_state.index('static func source_content_loader_by_name_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_by_name_state('),
            registry_state.index('static func source_content_loader_get_by_name_state('),
        )
        proof = BY_NAME_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_by_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderByNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_BY_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
