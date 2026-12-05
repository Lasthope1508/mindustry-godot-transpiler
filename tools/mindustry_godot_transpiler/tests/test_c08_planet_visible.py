import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
VISIBLE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetVisibleProof.gd'

PROOF_KEYS = [
    'visible_true_is_true',
    'visible_false_is_false',
    'visible_returns_one_key_envelope',
    'visible_returns_bool_not_int',
    'visible_true_not_int_one',
    'visible_deterministic',
    'visible_stateless_across_calls',
    'visible_result_has_visible_key',
]

EXPECTED_EXPRS = [
    '    public boolean visible(){',
    '        return visible;',
    'public class Planet extends UnlockableContent{',
]


class C08PlanetVisibleTests(unittest.TestCase):
    def test_c08_planet_visible_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.visible() (Planet.java:529-531) is the
        # third of the three bundled methods of N2586
        # (C8-22 SLOT-A, plan §7.3 -- the whole Planet
        # trio bundles into one slice number: same GD
        # home, same frame; N2586 ports hasGrid +
        # isLandable + visible):
        #     public boolean visible(){
        #         return visible;
        #     }
        # on `public class Planet extends
        # UnlockableContent` (Planet.java:31). One input
        # symbol (visible, the field value, a bool) +
        # one result symbol (visible). The Java field
        # `visible` (Planet.java:103) and the method
        # `visible()` (Planet.java:529) share a name;
        # the GD side has only the function
        # source_planet_visible_state and the result key
        # "visible". The N2586 ledger entry is shared by
        # all three bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585).
        self.assertIn(
            'Planet.visible()',
            ledger['N2586']['java_method'],
        )
        self.assertIn(
            'source_planet_visible_state_input.visible',
            ledger['N2586']['source_symbols'],
        )
        self.assertIn(
            'source_planet_visible_state_result.visible',
            ledger['N2586']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_visible_state',
            ledger['N2586']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetVisibleProof',
            ledger['N2586']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_visible_registration',
            'test_all_c08_planet_visible_input_evidence_is_exact',
            'test_planet_visible_state',
            'test_reference_graph_and_actual_c08_planet_visible',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2586']['tests'])
        for symbol_name in [
            'source_planet_visible_state_input.visible',
            'source_planet_visible_state_result.visible',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_visible_state'))
        self.assertTrue(ledger['N2586']['deferred_exprs'])

    def test_all_c08_planet_visible_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_planet_visible_state_input.visible',
            'source_planet_visible_state_result.visible',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_visible_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2586']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_visible_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.visible() (Planet.java:529-531) returns
        # the field value directly (field `visible =
        # true`, Planet.java:103): the frame carries the
        # precomputed bool, and the GD function is the
        # identity on it. This slice ports ONLY visible:
        # it does NOT touch hasGrid() (Planet.java:328-
        # 330, the first N2586 method) or isLandable()
        # (Planet.java:333-335, the second).
        self.assertIn('static func source_planet_visible_state(visible: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"visible": visible}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the three N2586 functions sit right
        # after source_liquid_stack_equals_state (N2585,
        # closes the stack family) in Java order
        # hasGrid -> isLandable -> visible, before
        # transformName.
        self.assertLess(
            registry_state.index('static func source_planet_is_landable_state('),
            registry_state.index('static func source_planet_visible_state('),
        )
        self.assertLess(
            registry_state.index('static func source_planet_visible_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): true stays true, false stays false,
        # the value is a real bool (not int 1), and
        # repeated calls agree.
        proof = VISIBLE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_visible(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetVisibleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_VISIBLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
