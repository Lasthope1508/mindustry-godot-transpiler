import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
CAN_EXTINGUISH_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidCanExtinguishProof.gd'

PROOF_KEYS = [
    'can_extinguish_both_low',
    'can_extinguish_flam_below_boundary',
    'can_extinguish_flam_at_boundary',
    'can_extinguish_flam_above_boundary',
    'can_extinguish_temp_at_boundary',
    'can_extinguish_temp_above_boundary',
    'can_extinguish_flam_high',
    'can_extinguish_both_high',
]

EXPECTED_EXPRS = [
    '    public boolean canExtinguish(){',
    '        return flammability < 0.1f && temperature <= 0.5f;',
    'public class Liquid extends UnlockableContent implements Senseable{',
]


class C08LiquidCanExtinguishTests(unittest.TestCase):
    def test_c08_liquid_can_extinguish_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Liquid.canExtinguish() (Liquid.java:115-117) is the
        # first of the two bundled methods of N2587
        # (C8-22 SLOT-B, plan §7.3 -- the whole Liquid
        # pair bundles into one slice number: same GD
        # home, same frame; N2587 ports canExtinguish +
        # barColor):
        #     public boolean canExtinguish(){
        #         return flammability < 0.1f && temperature <= 0.5f;
        #     }
        # on `public class Liquid extends
        # UnlockableContent implements Senseable`
        # (Liquid.java:20). The frame carries the two
        # precomputed floats (flammability
        # Liquid.java:38, temperature Liquid.java:40,
        # default 0.5f) -- never the live Liquid. The
        # N2587 ledger entry is shared by both bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586).
        self.assertIn(
            'Liquid.canExtinguish()',
            ledger['N2587']['java_method'],
        )
        self.assertIn(
            'source_liquid_can_extinguish_state_input.flammability',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_can_extinguish_state_input.temperature',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_can_extinguish_state_result.can_extinguish',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_can_extinguish_state',
            ledger['N2587']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidCanExtinguishProof',
            ledger['N2587']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_can_extinguish_registration',
            'test_all_c08_liquid_can_extinguish_input_evidence_is_exact',
            'test_liquid_can_extinguish_state',
            'test_reference_graph_and_actual_c08_liquid_can_extinguish',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2587']['tests'])
        for symbol_name in [
            'source_liquid_can_extinguish_state_input.flammability',
            'source_liquid_can_extinguish_state_input.temperature',
            'source_liquid_can_extinguish_state_result.can_extinguish',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_can_extinguish_state'))
        self.assertTrue(ledger['N2587']['deferred_exprs'])

    def test_all_c08_liquid_can_extinguish_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_liquid_can_extinguish_state_input.flammability',
            'source_liquid_can_extinguish_state_input.temperature',
            'source_liquid_can_extinguish_state_result.can_extinguish',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_can_extinguish_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2587']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_can_extinguish_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Liquid.canExtinguish() (Liquid.java:115-117) is
        # a pure predicate on two precomputed floats:
        # the liquid can extinguish fire exactly when
        # its flammability is below 0.1 and its
        # temperature is at most 0.5. The two
        # thresholds differ: flammability uses strict
        # `< 0.1f`, temperature uses `<= 0.5f`.
        # This slice ports ONLY canExtinguish: it does
        # NOT touch barColor() (Liquid.java:119-121,
        # the second N2587 method).
        self.assertIn('static func source_liquid_can_extinguish_state(flammability: float, temperature: float) -> Dictionary:', registry_state)
        self.assertIn('return {"can_extinguish": flammability < 0.1 and temperature <= 0.5}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the two N2587 functions sit right
        # after source_planet_visible_state (N2586,
        # closes the Planet trio) in Java order
        # canExtinguish -> barColor, before
        # transformName.
        self.assertLess(
            registry_state.index('static func source_planet_visible_state('),
            registry_state.index('static func source_liquid_can_extinguish_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_can_extinguish_state('),
            registry_state.index('static func source_liquid_bar_color_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_can_extinguish_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the 4-combination truth
        # table of the two precomputed floats plus the
        # boundary edges of each threshold -- at
        # exactly 0.1 flammability the result is
        # false (`<`), at exactly 0.5 temperature
        # the result is true (`<=`).
        proof = CAN_EXTINGUISH_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_can_extinguish(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidCanExtinguishProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_CAN_EXTINGUISH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
