import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
DISPLAY_DESCRIPTION_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentDisplayDescriptionProof.gd'

PROOF_KEYS = [
    'display_description_no_mod',
    'display_description_with_mod',
    'display_description_empty_description_no_mod',
    'display_description_empty_description_with_mod',
    'display_description_suffix_not_used_without_mod',
    'display_description_newline_in_suffix',
    'display_description_returns_one_key_envelope',
    'display_description_value_is_string',
]

EXPECTED_EXPRS = [
    '    public String displayDescription(){',
    '        return minfo.mod == null ? description : description + "\\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName);',
    'public abstract class UnlockableContent extends MappableContent{',
]


class C08UnlockableContentDisplayDescriptionTests(unittest.TestCase):
    def test_c08_unlockable_content_display_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnlockableContent.displayDescription()
        # (UnlockableContent.java:140-142) is the
        # fifth of the five bundled methods of
        # N2607 (C8-26 SLOT-A2, Tier A -- the
        # ContentLoader + Content leftovers):
        #     public String displayDescription(){
        #         return minfo.mod == null ? description : description + "\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName);
        #     }
        # on `public abstract class
        # UnlockableContent extends MappableContent`
        # (UnlockableContent.java:25). The frame
        # carries the description, whether a mod
        # loaded this content (minfo.mod != null),
        # and the mod suffix -- "\n" + the bundle
        # lookup -- PRECOMPUTED (the bundle lookup
        # is not modeled). The N2607 ledger entry
        # is shared by all five bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of N1800/N2585/N2599).
        self.assertIn(
            'UnlockableContent.displayDescription()',
            ledger['N2607']['java_method'],
        )
        self.assertIn(
            'source_unlockable_content_display_description_state_input.description',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_unlockable_content_display_description_state_input.mod_present',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_unlockable_content_display_description_state_input.mod_suffix',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_unlockable_content_display_description_state_result.display_description',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unlockable_content_display_description_state',
            ledger['N2607']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnlockableContentDisplayDescriptionProof',
            ledger['N2607']['runtime_proof'],
        )
        for name in [
            'test_c08_unlockable_content_display_description_registration',
            'test_all_c08_unlockable_content_display_description_input_evidence_is_exact',
            'test_unlockable_content_display_description_state',
            'test_reference_graph_and_actual_c08_unlockable_content_display_description',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2607']['tests'])
        for symbol_name in [
            'source_unlockable_content_display_description_state_input.description',
            'source_unlockable_content_display_description_state_input.mod_present',
            'source_unlockable_content_display_description_state_input.mod_suffix',
            'source_unlockable_content_display_description_state_result.display_description',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ctype/UnlockableContent.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_display_description_state'))
        self.assertTrue(ledger['N2607']['deferred_exprs'])

    def test_all_c08_unlockable_content_display_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in [
            'source_unlockable_content_display_description_state_input.description',
            'source_unlockable_content_display_description_state_input.mod_present',
            'source_unlockable_content_display_description_state_input.mod_suffix',
            'source_unlockable_content_display_description_state_result.display_description',
        ]:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_display_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_display_description_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # UnlockableContent.displayDescription()
        # (UnlockableContent.java:140-142): the
        # ternary picks the bare description when
        # no mod loaded the content (minfo.mod ==
        # null) and appends the precomputed mod
        # suffix ("\n" + the bundle lookup) when
        # one did. The bundle lookup is NOT
        # modeled -- the frame carries mod_suffix
        # already computed.
        self.assertIn('static func source_unlockable_content_display_description_state(description: String, mod_present: bool, mod_suffix: String) -> Dictionary:', registry_state)
        self.assertIn('return {"display_description": description if not mod_present else description + mod_suffix}', registry_state)
        # Java order in the class: isBanned (128)
        # and isOnPlanet (132) come BEFORE
        # displayDescription (140), which comes
        # BEFORE isHidden (229), so the GD function
        # lives between
        # source_unlockable_content_is_on_planet_state
        # and source_unlockable_content_is_hidden_state,
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_unlockable_content_is_on_planet_state('),
            registry_state.index('static func source_unlockable_content_display_description_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unlockable_content_display_description_state('),
            registry_state.index('static func source_unlockable_content_is_hidden_state('),
        )
        proof = DISPLAY_DESCRIPTION_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_display_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentDisplayDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_DISPLAY_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
