import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
TRANSFORM_NAME_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderTransformNameProof.gd'

PROOF_KEYS = [
    'transform_name_null_mod_returns_name',
    'transform_name_mod_prefixes_name',
    'transform_name_empty_name_with_mod',
    'transform_name_empty_name_null_mod',
    'transform_name_mod_name_with_dash',
    'transform_name_name_with_dash_null_mod',
    'transform_name_empty_mod_name_still_prefixes',
    'transform_name_returns_one_key_envelope',
]


class C08ContentLoaderTransformNameTests(unittest.TestCase):
    def test_c08_content_loader_transform_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2553']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_transform_name_state')
        # ContentLoader.transformName(String)
        # (ContentLoader.java:184-186) is a pure
        # function on the frame: currentMod is a
        # precomputed input (null, or the mod name
        # string); null returns the name unchanged
        # (no dash added), otherwise the result is
        # modName + "-" + name -- the dash appears
        # only when a mod is set. The whole class
        # ContentLoader was 0-hit in the ledger
        # before N2551, and this method is CLEAN --
        # no twin-register.
        self.assertEqual(
            ledger['N2553']['java_method'],
            'ContentLoader.transformName(String)',
        )
        self.assertEqual(
            ledger['N2553']['source_symbols'],
            [
                'source_content_loader_transform_name_state_input.name',
                'source_content_loader_transform_name_state_input.current_mod_name',
                'source_content_loader_transform_name_state_result.transformed_name',
            ],
        )
        for name in ledger['N2553']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_transform_name_state'))
        self.assertEqual(ledger['N2553']['runtime_proof'], '/root/C08ContentLoaderTransformNameProof')
        self.assertEqual(
            ledger['N2553']['tests'],
            [
                'test_c08_content_loader_transform_name_registration',
                'test_all_c08_content_loader_transform_name_input_evidence_is_exact',
                'test_content_loader_transform_name_state',
                'test_reference_graph_and_actual_c08_content_loader_transform_name',
            ],
        )
        self.assertTrue(ledger['N2553']['deferred_exprs'])

    def test_all_c08_content_loader_transform_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2553']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_transform_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2553']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_transform_name_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.transformName(String)
        # (ContentLoader.java:184-186): currentMod ==
        # null returns the name unchanged (no dash);
        # otherwise the result is currentMod.name +
        # "-" + name -- the dash appears only when a
        # mod is set.
        self.assertIn('static func source_content_loader_transform_name_state(name: String, current_mod_name) -> Dictionary:', registry_state)
        self.assertIn('if current_mod_name == null:', registry_state)
        self.assertIn('return {"transformed_name": name}', registry_state)
        self.assertIn('return {"transformed_name": current_mod_name + "-" + name}', registry_state)
        # Java order in the class: transformName
        # (184) comes BEFORE getByID (242), so the
        # GD function lives before
        # source_content_loader_get_by_id_state (N2551),
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_transform_name_state('),
            registry_state.index('static func source_content_loader_get_by_id_state('),
        )
        proof = TRANSFORM_NAME_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_transform_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderTransformNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_TRANSFORM_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
