import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
IS_HIDDEN_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectIsHiddenProof.gd'

PROOF_KEYS = [
    'is_hidden_equal_name_returns_true',
    'is_hidden_unequal_shown_returns_false',
    'is_hidden_unequal_unshown_returns_true',
    'is_hidden_equal_unshown_returns_true',
    'is_hidden_returns_bool_not_int',
    'is_hidden_returns_one_key_envelope',
    'is_hidden_show_drives_output',
    'is_hidden_equality_drives_output',
]

EXPECTED_EXPRS = [
    '    public boolean isHidden(){',
    '        return localizedName.equals(name) || !show;',
    'public class StatusEffect extends UnlockableContent{',
]


class C08StatusEffectIsHiddenTests(unittest.TestCase):
    def test_c08_status_effect_is_hidden_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # StatusEffect.isHidden() (StatusEffect.java:93-95)
        # is the third of the seven bundled methods of
        # N2583 (C8-21 SLOT-A, plan §7.3 -- the whole
        # isHidden() family bundles into one slice
        # number: same decl, same GD home, same frame;
        # N2583 ports the 7 overrides of
        # UnlockableContent.isHidden()):
        #     @Override
        #     public boolean isHidden(){
        #         return localizedName.equals(name) || !show;
        #     }
        # on `public class StatusEffect extends
        # UnlockableContent` (StatusEffect.java:17). The
        # equality `localizedName.equals(name)` is a
        # precomputed bool input (String.equals compares
        # by value; the frame does not carry the two
        # strings) and `show` (StatusEffect.java:53,
        # `public boolean show = true;`) is a precomputed
        # bool input. The N2583 ledger entry is shared
        # by all seven bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of N1800/N1803/
        # N1807/N2581/N2582).
        self.assertIn(
            'StatusEffect.isHidden()',
            ledger['N2583']['java_method'],
        )
        self.assertIn(
            'source_status_effect_is_hidden_state_input.localized_name_equals_name',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'source_status_effect_is_hidden_state_input.show',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'source_status_effect_is_hidden_state_result.is_hidden',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_status_effect_is_hidden_state',
            ledger['N2583']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StatusEffectIsHiddenProof',
            ledger['N2583']['runtime_proof'],
        )
        for name in [
            'test_c08_status_effect_is_hidden_registration',
            'test_all_c08_status_effect_is_hidden_input_evidence_is_exact',
            'test_status_effect_is_hidden_state',
            'test_reference_graph_and_actual_c08_status_effect_is_hidden',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2583']['tests'])
        for symbol_name in [
            'source_status_effect_is_hidden_state_input.localized_name_equals_name',
            'source_status_effect_is_hidden_state_input.show',
            'source_status_effect_is_hidden_state_result.is_hidden',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/type/StatusEffect.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_is_hidden_state'))
        self.assertTrue(ledger['N2583']['deferred_exprs'])

    def test_all_c08_status_effect_is_hidden_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_status_effect_is_hidden_state_input.localized_name_equals_name',
            'source_status_effect_is_hidden_state_input.show',
            'source_status_effect_is_hidden_state_result.is_hidden',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_is_hidden_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2583']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_is_hidden_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # StatusEffect.isHidden() (StatusEffect.java:93-95)
        # returns `localizedName.equals(name) || !show`
        # with both operands precomputed as bool inputs,
        # in the one-key {"is_hidden": ...} envelope.
        # `name` is the Content internal name and
        # `localizedName` is inherited from
        # UnlockableContent -- this slice ports ONLY the
        # precomputed equality plus `show`, it does NOT
        # model bundle localization. It does NOT touch
        # getContentType() (N2581, same file) or
        # toString() (StatusEffect.java:244-246, a spare
        # for C8-21 SLOT-B).
        self.assertIn('static func source_status_effect_is_hidden_state(localized_name_equals_name: bool, show: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"is_hidden": localized_name_equals_name or not show}', registry_state)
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
            registry_state.index('static func source_liquid_is_hidden_state('),
            registry_state.index('static func source_status_effect_is_hidden_state('),
        )
        self.assertLess(
            registry_state.index('static func source_status_effect_is_hidden_state('),
            registry_state.index('static func source_unit_type_is_hidden_state('),
        )
        self.assertLess(
            registry_state.index('static func source_status_effect_is_hidden_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state) and pins the full truth table of the
        # OR: equal name -> true whatever `show` is;
        # unequal + shown -> false; unequal + unshown
        # -> true. The value is a real bool (not int
        # 0/1), the result is a one-key envelope, and
        # both inputs drive the output.
        proof = IS_HIDDEN_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_is_hidden(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectIsHiddenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_IS_HIDDEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
