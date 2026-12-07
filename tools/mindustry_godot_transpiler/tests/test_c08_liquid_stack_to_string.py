import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
TO_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidStackToStringProof.gd'

PROOF_KEYS = [
    'to_string_water_one_point_five',
    'to_string_amount_two_renders_point_zero',
    'to_string_amount_quarter',
    'to_string_amount_half',
    'to_string_result_is_string',
    'to_string_returns_one_key_envelope',
    'to_string_stateless_across_calls',
    'to_string_large_ordinary_amount',
]

EXPECTED_EXPRS = [
    '    public String toString(){',
    '        return "LiquidStack{" +',
    '        "liquid=" + liquid +',
    '        ", amount=" + amount +',
    "        '}';",
    'public class LiquidStack implements Comparable<LiquidStack>{',
]


class C08LiquidStackToStringTests(unittest.TestCase):
    def test_c08_liquid_stack_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LiquidStack.toString() (LiquidStack.java:
        # 74-78) is the second of the three bundled
        # methods of N2601 (C8-25 SLOT-A):
        #     public String toString(){
        #         return "LiquidStack{" +
        #         "liquid=" + liquid +
        #         ", amount=" + amount +
        #         '}';
        #     }
        # on `public class LiquidStack implements
        # Comparable<LiquidStack>` (LiquidStack.java:
        # 7). The liquid prints through Liquid.
        # toString() = localizedName (Liquid.java:
        # 184-186, ported in N2584), so the frame
        # carries the precomputed localized name plus
        # the float amount. The N2601 ledger entry is
        # shared by all three bundled methods, so this
        # test asserts its own method/symbols/proof
        # are present in the combined entry ("; "
        # separator precedent of N1800/N2585/N2599).
        self.assertIn(
            'LiquidStack.toString()',
            ledger['N2601']['java_method'],
        )
        self.assertIn(
            'source_liquid_stack_to_string_state_input.liquid_name',
            ledger['N2601']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_stack_to_string_state_input.amount',
            ledger['N2601']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_stack_to_string_state_result.to_string',
            ledger['N2601']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_stack_to_string_state',
            ledger['N2601']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidStackToStringProof',
            ledger['N2601']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_stack_to_string_registration',
            'test_all_c08_liquid_stack_to_string_input_evidence_is_exact',
            'test_liquid_stack_to_string_state',
            'test_reference_graph_and_actual_c08_liquid_stack_to_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2601']['tests'])
        for symbol_name in [
            'source_liquid_stack_to_string_state_input.liquid_name',
            'source_liquid_stack_to_string_state_input.amount',
            'source_liquid_stack_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_stack_to_string_state'))
        self.assertTrue(ledger['N2601']['deferred_exprs'])

    def test_all_c08_liquid_stack_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_liquid_stack_to_string_state_input.liquid_name',
            'source_liquid_stack_to_string_state_input.amount',
            'source_liquid_stack_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_stack_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/LiquidStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2601']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_stack_to_string_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # LiquidStack.toString() (LiquidStack.java:
        # 74-78) renders the braced form with the
        # liquid (printed through Liquid.toString() =
        # localizedName, Liquid.java:184-186, ported
        # in N2584) and the float amount. The frame
        # carries the precomputed localized name --
        # this slice does NOT port Liquid.toString()
        # again. TRAP (float rendering): Java
        # Float.toString and GD str(float) diverge at
        # extreme magnitudes (scientific notation), so
        # the proof pins only ordinary values where
        # both agree.
        self.assertIn('static func source_liquid_stack_to_string_state(liquid_name: String, amount: float) -> Dictionary:', registry_state)
        self.assertIn('return {"to_string": "LiquidStack{liquid=" + liquid_name + ", amount=" + str(amount) + "}"}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the three N2601 functions sit
        # right after the N2585 stack family in bundle
        # order ItemStack -> LiquidStack -> PayloadStack,
        # before source_planet_has_grid_state (N2586).
        self.assertLess(
            registry_state.index('static func source_item_stack_to_string_state('),
            registry_state.index('static func source_liquid_stack_to_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_stack_to_string_state('),
            registry_state.index('static func source_payload_stack_to_string_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_stack_to_string_state('),
            registry_state.index('static func source_planet_has_grid_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): ordinary float amounts render the
        # same on both sides (1.5, 2.0 with the
        # trailing .0, 0.25, 0.5, 1234.5); the result
        # is a real String, a one-key envelope, and
        # repeated calls agree.
        proof = TO_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_stack_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidStackToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_STACK_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
