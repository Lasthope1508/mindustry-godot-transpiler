import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
IS_HIDDEN_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorPresetIsHiddenProof.gd'

PROOF_KEYS = [
    'is_hidden_true_when_no_description',
    'is_hidden_false_when_description_present',
    'is_hidden_returns_bool_not_int',
    'is_hidden_different_inputs_differ',
    'is_hidden_stateless_across_calls',
    'is_hidden_input_not_hardcoded',
    'is_hidden_returns_one_key_envelope',
    'is_hidden_negates_description_presence',
]

EXPECTED_EXPRS = [
    '    public boolean isHidden(){',
    '        return description == null;',
    'public class SectorPreset extends UnlockableContent{',
]


class C08SectorPresetIsHiddenTests(unittest.TestCase):
    def test_c08_sector_preset_is_hidden_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorPreset.isHidden() (SectorPreset.java:123-125)
        # is the sixth of the seven bundled methods of
        # N2583 (C8-21 SLOT-A, plan §7.3 -- the whole
        # isHidden() family bundles into one slice
        # number: same decl, same GD home, same frame;
        # N2583 ports the 7 overrides of
        # UnlockableContent.isHidden()):
        #     @Override
        #     public boolean isHidden(){
        #         return description == null;
        #     }
        # on `public class SectorPreset extends
        # UnlockableContent` (SectorPreset.java:13). One
        # line, returns whether `description` is null --
        # `description` is the @Nullable field inherited
        # from UnlockableContent (UnlockableContent.java:32,
        # `public @Nullable String description, details,
        # credit;`), modeled as a precomputed bool input
        # `description_present` (the frame models the
        # PRESENCE of the description, not its string
        # content). The N2583 ledger entry is shared by
        # all seven bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N1803/N1807/
        # N2581/N2582).
        self.assertIn(
            'SectorPreset.isHidden()',
            ledger['N2583']['java_method'],
        )
        self.assertIn(
            'source_sector_preset_is_hidden_state_input.description_present',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'source_sector_preset_is_hidden_state_result.is_hidden',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_preset_is_hidden_state',
            ledger['N2583']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorPresetIsHiddenProof',
            ledger['N2583']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_preset_is_hidden_registration',
            'test_all_c08_sector_preset_is_hidden_input_evidence_is_exact',
            'test_sector_preset_is_hidden_state',
            'test_reference_graph_and_actual_c08_sector_preset_is_hidden',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2583']['tests'])
        expected_sources = {
            'source_sector_preset_is_hidden_state_input.description_present': 'core/src/mindustry/ctype/UnlockableContent.java',
            'source_sector_preset_is_hidden_state_result.is_hidden': 'core/src/mindustry/type/SectorPreset.java',
        }
        for symbol_name, expected_source in expected_sources.items():
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], expected_source)
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_is_hidden_state'))
        self.assertTrue(ledger['N2583']['deferred_exprs'])

    def test_all_c08_sector_preset_is_hidden_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_sector_preset_is_hidden_state_input.description_present',
            'source_sector_preset_is_hidden_state_result.is_hidden',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_is_hidden_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/SectorPreset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2583']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_preset_is_hidden_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # SectorPreset.isHidden() (SectorPreset.java:123-125)
        # returns `description == null` with the
        # presence of `description` precomputed as the
        # bool input `description_present`, in the
        # one-key {"is_hidden": not description_present}
        # envelope. This slice ports ONLY isHidden: it
        # does NOT touch getContentType() (N2582, same
        # file) or the sector-preset loading path.
        self.assertIn('static func source_sector_preset_is_hidden_state(description_present: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"is_hidden": not description_present}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the seven N2583 functions sit in
        # ContentType ordinal order item(0) < liquid(4)
        # < status_effect(5) < unit_type(6) <
        # weather(7) < sector_preset(9) < planet(13),
        # after the getContentType family and before
        # transformName.
        self.assertLess(
            registry_state.index('static func source_weather_is_hidden_state('),
            registry_state.index('static func source_sector_preset_is_hidden_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_preset_is_hidden_state('),
            registry_state.index('static func source_planet_is_hidden_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_preset_is_hidden_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): no description in gives true out, a
        # description present gives false out, the value
        # is a real bool (not int 0/1), different
        # inputs differ, repeated calls agree, the
        # input is not hard-coded, the result is a
        # one-key envelope, and the output negates the
        # description presence exactly.
        proof = IS_HIDDEN_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_preset_is_hidden(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorPresetIsHiddenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_PRESET_IS_HIDDEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
