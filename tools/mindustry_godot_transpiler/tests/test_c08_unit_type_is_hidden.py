import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
IS_HIDDEN_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeIsHiddenProof.gd'

PROOF_KEYS = [
    'is_hidden_true_returns_true',
    'is_hidden_false_returns_false',
    'is_hidden_returns_bool_not_int',
    'is_hidden_different_inputs_differ',
    'is_hidden_stateless_across_calls',
    'is_hidden_input_not_hardcoded',
    'is_hidden_returns_one_key_envelope',
    'is_hidden_matches_input_exactly',
]

EXPECTED_EXPRS = [
    '    public boolean isHidden(){',
    '        return hidden;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]


class C08UnitTypeIsHiddenTests(unittest.TestCase):
    def test_c08_unit_type_is_hidden_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.isHidden() (UnitType.java:783-785) is
        # the fourth of the seven bundled methods of
        # N2583 (C8-21 SLOT-A, plan §7.3 -- the whole
        # isHidden() family bundles into one slice
        # number: same decl, same GD home, same frame;
        # N2583 ports the 7 overrides of
        # UnlockableContent.isHidden()):
        #     @Override
        #     public boolean isHidden(){
        #         return hidden;
        #     }
        # on `public class UnitType extends
        # UnlockableContent implements Senseable`
        # (UnitType.java:43). One line, returns the
        # `hidden` field (UnitType.java:237, `hidden =
        # false,` in the boolean field list), passed in
        # as a precomputed bool input. The N2583 ledger
        # entry is shared by all seven bundled methods,
        # so this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator precedent
        # of N1800/N1803/N1807/N2581/N2582).
        self.assertIn(
            'UnitType.isHidden()',
            ledger['N2583']['java_method'],
        )
        self.assertIn(
            'source_unit_type_is_hidden_state_input.hidden',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'source_unit_type_is_hidden_state_result.is_hidden',
            ledger['N2583']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unit_type_is_hidden_state',
            ledger['N2583']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeIsHiddenProof',
            ledger['N2583']['runtime_proof'],
        )
        for name in [
            'test_c08_unit_type_is_hidden_registration',
            'test_all_c08_unit_type_is_hidden_input_evidence_is_exact',
            'test_unit_type_is_hidden_state',
            'test_reference_graph_and_actual_c08_unit_type_is_hidden',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2583']['tests'])
        for symbol_name in [
            'source_unit_type_is_hidden_state_input.hidden',
            'source_unit_type_is_hidden_state_result.is_hidden',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/type/UnitType.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_is_hidden_state'))
        self.assertTrue(ledger['N2583']['deferred_exprs'])

    def test_all_c08_unit_type_is_hidden_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_unit_type_is_hidden_state_input.hidden',
            'source_unit_type_is_hidden_state_result.is_hidden',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_is_hidden_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2583']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_is_hidden_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # UnitType.isHidden() (UnitType.java:783-785)
        # returns the `hidden` field (UnitType.java:237,
        # `hidden = false,` in the boolean field list),
        # passed in as a precomputed bool input and
        # returned unchanged in the one-key
        # {"is_hidden": hidden} envelope. This slice
        # ports ONLY isHidden: it does NOT touch
        # getContentType() (N2581, same file) or
        # supportsEnv(int) (UnitType.java:754-756 -- a
        # REAL twin of N1631 Block.supportsEnv, twin-
        # pending, needs its own approval) or
        # needsBodyOutline() (UnitType.java:1217-1219,
        # a spare for later slices).
        self.assertIn('static func source_unit_type_is_hidden_state(hidden: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"is_hidden": hidden}', registry_state)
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
            registry_state.index('static func source_status_effect_is_hidden_state('),
            registry_state.index('static func source_unit_type_is_hidden_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unit_type_is_hidden_state('),
            registry_state.index('static func source_weather_is_hidden_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unit_type_is_hidden_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): true in gives true out, false in
        # gives false out, the value is a real bool
        # (not int 0/1), different inputs differ,
        # repeated calls agree, the input is not
        # hard-coded, the result is a one-key
        # envelope, and the output matches the input
        # exactly.
        proof = IS_HIDDEN_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_is_hidden(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeIsHiddenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_IS_HIDDEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
