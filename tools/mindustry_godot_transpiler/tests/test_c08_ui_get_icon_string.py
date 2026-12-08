import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
UI_STATE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIGetIconStringProof.gd'

PROOF_KEYS = [
    'icon_string_returns_icon_when_present',
    'icon_string_falls_back_to_default_when_absent',
    'icon_string_absent_ignores_icon_value',
    'icon_string_present_ignores_fallback',
    'icon_string_is_string',
    'icon_string_returns_one_key_envelope',
    'icon_string_deterministic',
    'icon_string_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public TextureRegionDrawable getIcon(String name, String def){',
    '        if(Icon.icons.containsKey(name)) return Icon.icons.get(name);',
    '        return getIcon(def);',
    'public class UI implements ApplicationListener, Loadable{',
]


class C08UiGetIconStringTests(unittest.TestCase):
    def test_c08_ui_get_icon_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UI.getIcon(String, String) (UI.java:283-284) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'UI.getIcon(String, String)',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_ui_get_icon_string_state_input.name',
            'source_ui_get_icon_string_state_input.def',
            'source_ui_get_icon_string_state_input.icon_present',
            'source_ui_get_icon_string_state_input.icon',
            'source_ui_get_icon_string_state_input.fallback_icon',
            'source_ui_get_icon_string_state_result.icon',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceUIState.source_ui_get_icon_string_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UIGetIconStringProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_ui_get_icon_string_registration',
            'test_all_c08_ui_get_icon_string_input_evidence_is_exact',
            'test_ui_get_icon_string_state',
            'test_reference_graph_and_actual_c08_ui_get_icon_string',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_ui_get_icon_string_state_input.name',
            'source_ui_get_icon_string_state_input.def',
            'source_ui_get_icon_string_state_input.icon_present',
            'source_ui_get_icon_string_state_input.icon',
            'source_ui_get_icon_string_state_input.fallback_icon',
            'source_ui_get_icon_string_state_result.icon',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_get_icon_string_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_ui_get_icon_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_ui_get_icon_string_state_input.name',
            'source_ui_get_icon_string_state_input.def',
            'source_ui_get_icon_string_state_input.icon_present',
            'source_ui_get_icon_string_state_input.icon',
            'source_ui_get_icon_string_state_input.fallback_icon',
            'source_ui_get_icon_string_state_result.icon',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_get_icon_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_get_icon_string_state(self):
        gd_state = UI_STATE.read_text(encoding='utf-8')
        # UI.getIcon(String, String) (UI.java:283-284):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_ui_get_icon_string_state(name: String, def: String, icon_present: bool, icon: String, fallback_icon: String) -> Dictionary:', gd_state)
        self.assertIn('return {"icon": icon if icon_present else fallback_icon}', gd_state)
        self.assertLess(gd_state.index('static func source_ui_get_icon_state('), gd_state.index('static func source_ui_get_icon_string_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_get_icon_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIGetIconStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_GET_ICON_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
