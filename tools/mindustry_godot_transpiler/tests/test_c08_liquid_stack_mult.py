import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
C08LiquidStackMultProof_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidStackMultProof.gd'

PROOF_KEYS = [
    'mult_scales_amounts',
    'mult_no_rounding',
    'mult_zero_factor',
    'mult_empty_array',
    'mult_preserves_liquids',
    'mult_amounts_are_float',
    'mult_returns_one_key_envelope',
    'mult_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static LiquidStack[] mult(LiquidStack[] stacks, float amount){',
    '            copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);',
    'public class LiquidStack implements Comparable<LiquidStack>{',
]


class C08LiquidStackMultTests(unittest.TestCase):
    def test_c08_liquid_stack_mult_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LiquidStack.mult(LiquidStack[], float)
        # (LiquidStack.java:37-43) is one of the six bundled
        # methods of N2625 (C8-28 SLOT-B4, Tier B):
        #    public static LiquidStack[] mult(LiquidStack[] stacks, float amount){
        #         LiquidStack[] copy = new LiquidStack[stacks.length];
        #         for(int i = 0; i < copy.length; i++){
        #             copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);
        #         }
        #         return copy;
        #     }
        # A NEW array of fresh stack Dictionaries, each amount scaled by the factor with a PLAIN float multiplication -- NO rounding (unlike the ItemStack.mult of N2624, which uses arc Mathf.round on int amounts). The N2625 ledger entry is shared
        # by all six bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584).
        self.assertIn(
            'LiquidStack.mult(LiquidStack[], float)',
            ledger['N2625']['java_method'],
        )
        self.assertIn(
            'source_liquid_stack_mult_state_input.stacks',
            ledger['N2625']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_stack_mult_state_input.factor',
            ledger['N2625']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_stack_mult_state_result.stacks',
            ledger['N2625']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_stack_mult_state',
            ledger['N2625']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidStackMultProof',
            ledger['N2625']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_stack_mult_registration',
            'test_all_c08_liquid_stack_mult_input_evidence_is_exact',
            'test_liquid_stack_mult_state',
            'test_reference_graph_and_actual_c08_liquid_stack_mult',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2625']['tests'])
        for symbol_name in [
            'source_liquid_stack_mult_state_input.stacks',
            'source_liquid_stack_mult_state_input.factor',
            'source_liquid_stack_mult_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_stack_mult_state'))
        self.assertTrue(ledger['N2625']['deferred_exprs'])

    def test_all_c08_liquid_stack_mult_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_liquid_stack_mult_state_input.stacks',
            'source_liquid_stack_mult_state_input.factor',
            'source_liquid_stack_mult_state_result.stacks',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_stack_mult_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/LiquidStack.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2625']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_stack_mult_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # LiquidStack.mult(LiquidStack[], float)
        # (LiquidStack.java:37-43): A NEW array of fresh stack Dictionaries, each amount scaled by the factor with a PLAIN float multiplication -- NO rounding (unlike the ItemStack.mult of N2624, which uses arc Mathf.round on int amounts). This slice ports
        # ONLY this method among the stack helpers.
        self.assertIn('static func source_liquid_stack_mult_state(stacks: Array, factor: float) -> Dictionary:', registry_state)
        self.assertIn('return {"stacks": scaled}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: mult (Java 37-43) sits right after source_liquid_stack_equals_state (Java 33-35) in Java order, before source_liquid_stack_with_state (Java 45-51) and before the N2601 toString family.
        self.assertLess(
            registry_state.index('static func source_liquid_stack_equals_state('),
            registry_state.index('static func source_liquid_stack_mult_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_stack_mult_state('),
            registry_state.index('static func source_liquid_stack_with_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_stack_mult_state('),
            registry_state.index('static func source_liquid_stack_to_string_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the proof keys below pin every
        # branch.
        proof = C08LiquidStackMultProof_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_stack_mult(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidStackMultProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_STACK_MULT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
