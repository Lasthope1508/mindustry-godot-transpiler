import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
TO_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidToStringProof.gd'

PROOF_KEYS = [
    'to_string_empty_returns_empty',
    'to_string_name_returns_name',
    'to_string_other_returns_other',
    'to_string_returns_string_not_int',
    'to_string_different_inputs_differ',
    'to_string_stateless_across_calls',
    'to_string_input_not_hardcoded',
    'to_string_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public String toString(){',
    '        return localizedName;',
    'public class Liquid extends UnlockableContent implements Senseable{',
]


class C08LiquidToStringTests(unittest.TestCase):
    def test_c08_liquid_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Liquid.toString() (Liquid.java:184-186) is the
        # second of the three bundled methods of N2584
        # (C8-21 SLOT-B, plan §7.3 -- the whole toString()
        # family bundles into one slice number: same decl,
        # same GD home, same frame; N2584 ports the 3
        # overrides that return localizedName):
        #     public String toString(){
        #         return localizedName;
        #     }
        # on `public class Liquid extends UnlockableContent
        # implements Senseable` (Liquid.java:20). One line,
        # returns the `localizedName` field (inherited from
        # UnlockableContent, UnlockableContent.java:30,
        # `public String localizedName;`), passed in as a
        # precomputed String input. The N2584 ledger entry
        # is shared by all three bundled methods, so this
        # test asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of N1800/N1803/
        # N1807/N2581/N2582/N2583).
        self.assertIn(
            'Liquid.toString()',
            ledger['N2584']['java_method'],
        )
        self.assertIn(
            'source_liquid_to_string_state_input.localized_name',
            ledger['N2584']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_to_string_state_result.to_string',
            ledger['N2584']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_to_string_state',
            ledger['N2584']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidToStringProof',
            ledger['N2584']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_to_string_registration',
            'test_all_c08_liquid_to_string_input_evidence_is_exact',
            'test_liquid_to_string_state',
            'test_reference_graph_and_actual_c08_liquid_to_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2584']['tests'])
        for symbol_name in [
            'source_liquid_to_string_state_input.localized_name',
            'source_liquid_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_to_string_state'))
        self.assertTrue(ledger['N2584']['deferred_exprs'])

    def test_all_c08_liquid_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_liquid_to_string_state_input.localized_name',
            'source_liquid_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2584']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_to_string_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Liquid.toString() (Liquid.java:184-186) returns
        # the `localizedName` field (inherited from
        # UnlockableContent, UnlockableContent.java:30),
        # passed in as a precomputed String input and
        # returned unchanged in the one-key
        # {"to_string": localized_name} envelope. This
        # slice ports ONLY toString: it does NOT touch
        # getContentType() (N2581, same file),
        # isHidden() (N2583, same file), canExtinguish()
        # or barColor() (spares for C8-21 BACKUP-E).
        self.assertIn('static func source_liquid_to_string_state(localized_name: String) -> Dictionary:', registry_state)
        self.assertIn('return {"to_string": localized_name}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the three N2584 functions sit right
        # after source_planet_is_hidden_state (N2583,
        # closes the isHidden family) in ContentType
        # ordinal order item(0) < liquid(4) <
        # status_effect(5), before transformName.
        self.assertLess(
            registry_state.index('static func source_item_to_string_state('),
            registry_state.index('static func source_liquid_to_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_to_string_state('),
            registry_state.index('static func source_status_effect_to_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_to_string_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the empty string in gives the empty
        # string out, the internal name in gives the
        # name out, a different localized name in gives
        # it out unchanged, the value is a real String
        # (not int), different inputs differ, repeated
        # calls agree, the input is not hard-coded, and
        # the result is a one-key envelope.
        proof = TO_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
