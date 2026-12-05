import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
BAR_COLOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidBarColorProof.gd'

PROOF_KEYS = [
    'bar_color_present_red',
    'bar_color_present_blue',
    'bar_color_absent_green',
    'bar_color_absent_yellow',
    'bar_color_present_same',
    'bar_color_present_alpha',
    'bar_color_absent_alpha',
    'bar_color_present_black',
]

EXPECTED_EXPRS = [
    '    public Color barColor(){',
    '        return barColor == null ? color : barColor;',
    'public class Liquid extends UnlockableContent implements Senseable{',
]


class C08LiquidBarColorTests(unittest.TestCase):
    def test_c08_liquid_bar_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Liquid.barColor() (Liquid.java:119-121) is the
        # second of the two bundled methods of N2587
        # (C8-22 SLOT-B, plan §7.3 -- the whole Liquid
        # pair bundles into one slice number: same GD
        # home, same frame; N2587 ports canExtinguish +
        # barColor):
        #     public Color barColor(){
        #         return barColor == null ? color : barColor;
        #     }
        # on `public class Liquid extends
        # UnlockableContent implements Senseable`
        # (Liquid.java:20). The frame carries the
        # presence of the @Nullable barColor field
        # (Liquid.java:34) as a bool plus both Colors
        # precomputed (color Liquid.java:30) -- never
        # the live Liquid. The N2587 ledger entry is
        # shared by both bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof
        # use the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586).
        self.assertIn(
            'Liquid.barColor()',
            ledger['N2587']['java_method'],
        )
        self.assertIn(
            'source_liquid_bar_color_state_input.bar_color_present',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_bar_color_state_input.bar_color',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_bar_color_state_input.color',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'source_liquid_bar_color_state_result.bar_color',
            ledger['N2587']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_bar_color_state',
            ledger['N2587']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidBarColorProof',
            ledger['N2587']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_bar_color_registration',
            'test_all_c08_liquid_bar_color_input_evidence_is_exact',
            'test_liquid_bar_color_state',
            'test_reference_graph_and_actual_c08_liquid_bar_color',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2587']['tests'])
        for symbol_name in [
            'source_liquid_bar_color_state_input.bar_color_present',
            'source_liquid_bar_color_state_input.bar_color',
            'source_liquid_bar_color_state_input.color',
            'source_liquid_bar_color_state_result.bar_color',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_bar_color_state'))
        self.assertTrue(ledger['N2587']['deferred_exprs'])

    def test_all_c08_liquid_bar_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_liquid_bar_color_state_input.bar_color_present',
            'source_liquid_bar_color_state_input.bar_color',
            'source_liquid_bar_color_state_input.color',
            'source_liquid_bar_color_state_result.bar_color',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_bar_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2587']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_bar_color_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Liquid.barColor() (Liquid.java:119-121) is a
        # pure branch on the presence of the @Nullable
        # barColor field: the bar color when set, else
        # the base color. The frame carries the field
        # presence as a bool plus both Colors
        # precomputed -- an absent barColor is a
        # missing Color, signalled by
        # bar_color_present, NOT Color black. This
        # slice ports ONLY barColor: it does NOT touch
        # canExtinguish() (Liquid.java:115-117, the
        # first N2587 method).
        self.assertIn('static func source_liquid_bar_color_state(bar_color_present: bool, bar_color: Color, color: Color) -> Dictionary:', registry_state)
        self.assertIn('return {"bar_color": bar_color if bar_color_present else color}', registry_state)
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
            registry_state.index('static func source_liquid_can_extinguish_state('),
            registry_state.index('static func source_liquid_bar_color_state('),
        )
        self.assertLess(
            registry_state.index('static func source_liquid_bar_color_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins both branches -- present
        # returns the bar color (even when it is
        # black), absent returns the base color (even
        # when the bar color passed in differs) --
        # and that alpha channels survive both
        # branches.
        proof = BAR_COLOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_bar_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidBarColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_BAR_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
