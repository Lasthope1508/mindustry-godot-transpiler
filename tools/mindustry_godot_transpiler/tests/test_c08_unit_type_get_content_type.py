import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_CONTENT_TYPE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeGetContentTypeProof.gd'

PROOF_KEYS = [
    'content_type_is_unit',
    'content_type_returns_only_one_key',
    'content_type_is_string',
    'content_type_not_status',
    'content_type_not_weather',
    'content_type_qualified_name',
    'content_type_deterministic',
    'content_type_is_enum_constant',
]

EXPECTED_EXPRS = [
    '    public ContentType getContentType(){',
    '        return ContentType.unit;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]


class C08UnitTypeGetContentTypeTests(unittest.TestCase):
    def test_c08_unit_type_get_content_type_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.getContentType() (UnitType.java:1454-1456)
        # is one of the five bundled methods of N2581
        # (C8-19, plan §7.3):
        #     @Override
        #     public ContentType getContentType(){
        #         return ContentType.unit;
        #     }
        # on `public class UnitType extends
        # UnlockableContent implements Senseable`
        # (UnitType.java:43). One line, returns the
        # constant enum ContentType.unit. GD models the
        # enum by its qualified Java name string (the
        # N1319/N2493 precedent). ContentType.unit is
        # the enum constant with folderName "units" and
        # contentClass UnitType.class
        # (ContentType.java:17). The N2581 ledger entry
        # is shared by all five bundled methods, so this
        # test asserts its own method/symbol/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of N1800/N1803/
        # N1807).
        self.assertIn(
            'UnitType.getContentType()',
            ledger['N2581']['java_method'],
        )
        self.assertIn(
            'source_unit_type_get_content_type_state_result.content_type',
            ledger['N2581']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unit_type_get_content_type_state',
            ledger['N2581']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeGetContentTypeProof',
            ledger['N2581']['runtime_proof'],
        )
        for name in [
            'test_c08_unit_type_get_content_type_registration',
            'test_all_c08_unit_type_get_content_type_input_evidence_is_exact',
            'test_unit_type_get_content_type_state',
            'test_reference_graph_and_actual_c08_unit_type_get_content_type',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2581']['tests'])
        symbol = symbols['source_unit_type_get_content_type_state_result.content_type']
        self.assertEqual(symbol['java_source'], 'core/src/mindustry/type/UnitType.java')
        self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_get_content_type_state'))
        self.assertTrue(ledger['N2581']['deferred_exprs'])

    def test_all_c08_unit_type_get_content_type_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        symbol = symbols['source_unit_type_get_content_type_state_result.content_type']
        with self.subTest(symbol='source_unit_type_get_content_type_state_result.content_type'):
            self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
            self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_get_content_type_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2581']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_get_content_type_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # UnitType.getContentType() (UnitType.java:1454-1456)
        # returns the constant ContentType.unit; the GD
        # function takes no params (the N2486 zero-param
        # precedent: no input schema) and returns the
        # one-key {"content_type": "ContentType.unit"}
        # envelope, the enum modeled by its qualified
        # Java name string (the N1319/N2493 precedent).
        # This slice ports ONLY getContentType: it does
        # NOT touch UnitType.supportsEnv(int) -- a REAL
        # TWIN of N1631 (Block.supportsEnv), twin-pending
        # and forbidden without separate twin approval
        # (draft §6.5) -- nor isHidden()/needsBodyOutline()
        # (spares, draft §7).
        self.assertIn('static func source_unit_type_get_content_type_state() -> Dictionary:', registry_state)
        self.assertIn('return {"content_type": "ContentType.unit"}', registry_state)
        # No function in this file returns the block constant
        # (the doc comments quote "ContentType.block" as the
        # N1319 precedent, so the check is on the return
        # line, not on the bare string).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the five N2581 functions sit right
        # after source_team_entry_get_content_type_state
        # (N2493, line 43) in ordinal order
        # item(0) < liquid(4) < status(5) < unit(6) <
        # weather(7), before transformName.
        self.assertLess(
            registry_state.index('static func source_status_effect_get_content_type_state('),
            registry_state.index('static func source_unit_type_get_content_type_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unit_type_get_content_type_state('),
            registry_state.index('static func source_weather_get_content_type_state('),
        )
        # The proof drives the pure function with no
        # inputs (no live tick, no game state): the
        # value is exactly "ContentType.unit", the
        # result carries exactly one key, the value is
        # a non-empty String, it is not a sibling enum
        # value (status/weather), it is a qualified enum
        # name, repeated calls agree, and the value is
        # a bare enum constant name.
        proof = GET_CONTENT_TYPE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_get_content_type(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeGetContentTypeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_GET_CONTENT_TYPE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
