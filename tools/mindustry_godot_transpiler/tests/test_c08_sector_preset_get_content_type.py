import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_CONTENT_TYPE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorPresetGetContentTypeProof.gd'

PROOF_KEYS = [
    'content_type_is_sector',
    'content_type_returns_only_one_key',
    'content_type_is_string',
    'content_type_not_planet',
    'content_type_not_error',
    'content_type_qualified_name',
    'content_type_deterministic',
    'content_type_is_enum_constant',
]

EXPECTED_EXPRS = [
    '    public ContentType getContentType(){',
    '        return ContentType.sector;',
    'public class SectorPreset extends UnlockableContent{',
]


class C08SectorPresetGetContentTypeTests(unittest.TestCase):
    def test_c08_sector_preset_get_content_type_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorPreset.getContentType() (SectorPreset.java:128-130) is
        # the first of the three bundled methods of N2582
        # (C8-20, plan §7.3 -- closing the getContentType()
        # family 8/8 with the five N2581 overrides):
        #     @Override
        #     public ContentType getContentType(){
        #         return ContentType.sector;
        #     }
        # on `public class SectorPreset extends
        # UnlockableContent` (SectorPreset.java:13). One line,
        # returns the constant enum ContentType.sector.
        # GD models the enum by its qualified Java name
        # string (the N1319/N2493 precedent).
        # ContentType.sector is the enum constant with
        # folderName "sectors" and contentClass
        # SectorPreset.class (ContentType.java:20). The N2582
        # ledger entry is shared by all three bundled
        # methods, so this test asserts its own
        # method/symbol/proof are present in the combined
        # entry (combined java_method, godot_owner and
        # runtime_proof use the "; " separator precedent
        # of N1800/N1803/N1807).
        self.assertIn(
            'SectorPreset.getContentType()',
            ledger['N2582']['java_method'],
        )
        self.assertIn(
            'source_sector_preset_get_content_type_state_result.content_type',
            ledger['N2582']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_preset_get_content_type_state',
            ledger['N2582']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorPresetGetContentTypeProof',
            ledger['N2582']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_preset_get_content_type_registration',
            'test_all_c08_sector_preset_get_content_type_input_evidence_is_exact',
            'test_sector_preset_get_content_type_state',
            'test_reference_graph_and_actual_c08_sector_preset_get_content_type',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2582']['tests'])
        symbol = symbols['source_sector_preset_get_content_type_state_result.content_type']
        self.assertEqual(symbol['java_source'], 'core/src/mindustry/type/SectorPreset.java')
        self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_get_content_type_state'))
        self.assertTrue(ledger['N2582']['deferred_exprs'])

    def test_all_c08_sector_preset_get_content_type_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        symbol = symbols['source_sector_preset_get_content_type_state_result.content_type']
        with self.subTest(symbol='source_sector_preset_get_content_type_state_result.content_type'):
            self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
            self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_get_content_type_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/SectorPreset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2582']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_preset_get_content_type_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # SectorPreset.getContentType() (SectorPreset.java:128-130)
        # returns the constant ContentType.sector; the GD
        # function takes no params (the N2486 zero-param
        # precedent: no input schema) and returns the
        # one-key {"content_type": "ContentType.sector"}
        # envelope, the enum modeled by its qualified
        # Java name string (the N1319/N2493 precedent).
        # This slice ports ONLY getContentType: it does
        # NOT touch isHidden() (123-125, returns
        # description == null, a spare, draft §7).
        self.assertIn('static func source_sector_preset_get_content_type_state() -> Dictionary:', registry_state)
        self.assertIn('return {"content_type": "ContentType.sector"}', registry_state)
        # No function in this file returns the block constant
        # (the doc comments quote "ContentType.block" as the
        # N1319 precedent, so the check is on the return
        # line, not on the bare string).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the three N2582 functions sit right
        # after source_weather_get_content_type_state
        # (N2581, ordinal 7) in ordinal order
        # sector(9) < error(12) < planet(13), before
        # transformName.
        self.assertLess(
            registry_state.index('static func source_weather_get_content_type_state('),
            registry_state.index('static func source_sector_preset_get_content_type_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_preset_get_content_type_state('),
            registry_state.index('static func source_error_content_get_content_type_state('),
        )
        # The proof drives the pure function with no
        # inputs (no live tick, no game state): the
        # value is exactly "ContentType.sector", the
        # result carries exactly one key, the value is
        # a non-empty String, it is not a sibling enum
        # value (planet/error), it is a qualified enum
        # name, repeated calls agree, and the value is
        # a bare enum constant name.
        proof = GET_CONTENT_TYPE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_preset_get_content_type(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorPresetGetContentTypeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_PRESET_GET_CONTENT_TYPE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
