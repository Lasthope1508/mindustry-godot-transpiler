import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
UI_STATE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIGetIconProof.gd'

PROOF_KEYS = [
    'icon_returns_icon_when_present',
    'icon_falls_back_to_atlas_error_when_absent',
    'icon_absent_ignores_icon_value',
    'icon_present_ignores_atlas',
    'icon_is_string',
    'icon_returns_one_key_envelope',
    'icon_deterministic',
    'icon_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public TextureRegionDrawable getIcon(String name){',
    '        if(Icon.icons.containsKey(name)) return Icon.icons.get(name);',
    '        return Core.atlas.getDrawable("error");',
    'public class UI implements ApplicationListener, Loadable{',
]


class C08UiGetIconTests(unittest.TestCase):
    def test_c08_ui_get_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UI.getIcon(String) (UI.java:278-279) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'UI.getIcon(String)',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_ui_get_icon_state_input.name',
            'source_ui_get_icon_state_input.icon_present',
            'source_ui_get_icon_state_input.icon',
            'source_ui_get_icon_state_input.atlas_drawable',
            'source_ui_get_icon_state_result.icon',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceUIState.source_ui_get_icon_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UIGetIconProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_ui_get_icon_registration',
            'test_all_c08_ui_get_icon_input_evidence_is_exact',
            'test_ui_get_icon_state',
            'test_reference_graph_and_actual_c08_ui_get_icon',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_ui_get_icon_state_input.name',
            'source_ui_get_icon_state_input.icon_present',
            'source_ui_get_icon_state_input.icon',
            'source_ui_get_icon_state_input.atlas_drawable',
            'source_ui_get_icon_state_result.icon',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_get_icon_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_ui_get_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_ui_get_icon_state_input.name',
            'source_ui_get_icon_state_input.icon_present',
            'source_ui_get_icon_state_input.icon',
            'source_ui_get_icon_state_input.atlas_drawable',
            'source_ui_get_icon_state_result.icon',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_get_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_get_icon_state(self):
        gd_state = UI_STATE.read_text(encoding='utf-8')
        # UI.getIcon(String) (UI.java:278-279):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_ui_get_icon_state(name: String, icon_present: bool, icon: String, atlas_drawable: String) -> Dictionary:', gd_state)
        self.assertIn('return {"icon": icon if icon_present else atlas_drawable}', gd_state)
        self.assertLess(gd_state.index('static func source_ui_get_icon_state('), gd_state.index('static func source_ui_get_icon_string_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_get_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIGetIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_GET_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
