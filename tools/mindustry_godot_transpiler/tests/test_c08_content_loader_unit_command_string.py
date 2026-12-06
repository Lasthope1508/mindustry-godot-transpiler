import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
UNIT_COMMAND_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderUnitCommandStringProof.gd'

PROOF_KEYS = [
    'unit_command_string_normal_branch',
    'unit_command_string_null_name_is_null',
    'unit_command_string_null_map_is_null',
    'unit_command_string_no_block_fallback',
    'unit_command_string_fallback_missing_keeps_name',
    'unit_command_string_missing_name_is_null',
    'unit_command_string_returns_content_passthrough',
    'unit_command_string_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public UnitCommand unitCommand(String name){',
    '        return getByName(ContentType.unitCommand, name);',
    '    }',
]


class C08ContentLoaderUnitCommandStringTests(unittest.TestCase):
    def test_c08_content_loader_unit_command_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentLoader.unitCommand(String)
        # (ContentLoader.java:392-394) is the fourth
        # of the four bundled methods of N2597
        # (C8-24 SLOT-B, the getByName String
        # family): a pure delegate into getByName
        # (N2554) with the type ordinal fixed to 16
        # (unitCommand): `return
        # getByName(ContentType.unitCommand, name);`
        # -- no logic copied, no bounds-check.
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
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
            'ContentLoader.unitCommand(String)',
            ledger['N2597']['java_method'],
        )
        self.assertIn(
            'source_content_loader_unit_command_string_state_input.name',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_unit_command_string_state_input.name_map',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_unit_command_string_state_input.fallback_map',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_unit_command_string_state_result.content',
            ledger['N2597']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_loader_unit_command_string_state',
            ledger['N2597']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentLoaderUnitCommandStringProof',
            ledger['N2597']['runtime_proof'],
        )
        for name in [
            'test_c08_content_loader_unit_command_string_registration',
            'test_all_c08_content_loader_unit_command_string_input_evidence_is_exact',
            'test_content_loader_unit_command_string_state',
            'test_reference_graph_and_actual_c08_content_loader_unit_command_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2597']['tests'])
        for symbol_name in [
            'source_content_loader_unit_command_string_state_input.name',
            'source_content_loader_unit_command_string_state_input.name_map',
            'source_content_loader_unit_command_string_state_input.fallback_map',
            'source_content_loader_unit_command_string_state_result.content',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                expected_source = 'core/src/mindustry/io/SaveFileReader.java' if symbol_name.endswith('.fallback_map') else 'core/src/mindustry/core/ContentLoader.java'
                self.assertEqual(symbol['java_source'], expected_source)
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_unit_command_string_state'))
        self.assertTrue(ledger['N2597']['deferred_exprs'])

    def test_all_c08_content_loader_unit_command_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_content_loader_unit_command_string_state_input.name',
            'source_content_loader_unit_command_string_state_input.name_map',
            'source_content_loader_unit_command_string_state_input.fallback_map',
            'source_content_loader_unit_command_string_state_result.content',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_unit_command_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2597']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_unit_command_string_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.unitCommand(String)
        # (ContentLoader.java:392-394): a single
        # delegate -- `return
        # getByName(ContentType.unitCommand, name);`
        # -- into
        # source_content_loader_get_by_name_state
        # (N2554) with the ordinal fixed to 16
        # (unitCommand); no logic copied. TRAP
        # (inherited name semantics): name == null
        # returns null before anything else; a null
        # per-type map returns null; the legacy-name
        # fallback applies ONLY when type ==
        # ContentType.block -- here the type is
        # always unitCommand, so the fallback NEVER
        # applies (unlike block(String), where it
        # always applies); a name absent from the
        # fallback keeps itself, and a name absent
        # from the per-type map returns null. TRAP
        # (sibling): unitCommand(int) (388) is a
        # DIFFERENT method delegating into getByID
        # (N2571) -- the `_string` suffix is
        # mandatory.
        self.assertIn('static func source_content_loader_unit_command_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(16, name, name_map, fallback_map)', registry_state)
        # Java order in the class: unitCommand(int)
        # (388) comes BEFORE unitCommand(String)
        # (392), which is the LAST method of the
        # ContentLoader family (the class ends at
        # 395), so the GD function lives after
        # source_content_loader_unit_command_int_state
        # (N2571) and is the last ContentLoader
        # state function in the file -- the next
        # line after it is the
        # source_content_registry_source_text_state
        # const that opens the registry-loading
        # section, pinned by assertLess both ways.
        self.assertLess(
            registry_state.index('static func source_content_loader_unit_command_int_state('),
            registry_state.index('static func source_content_loader_unit_command_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_unit_command_string_state('),
            registry_state.index('const source_content_registry_source_text_state'),
        )
        proof = UNIT_COMMAND_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_unit_command_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderUnitCommandStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_UNIT_COMMAND_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
