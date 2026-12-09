import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIFormatIconsProof.gd'

PROOF_KEYS = ['formatted_value', 'formatted_is_string', 'formatted_idempotent', 'formatted_result_has_key', 'formatted_result_size_one', 'formatted_no_colon_passthrough', 'formatted_unknown_passthrough', 'formatted_unicode_fallback']

EXPECTED_EXPRS = ['    public static String formatIcons(String s){', '        if(!s.contains(":")) return s;', 'public class UI implements ApplicationListener, Loadable{']

INPUT_SYMBOLS = ['source_ui_format_icons_input.s', 'source_ui_format_icons_input.icon_codes', 'source_ui_format_icons_input.unicode_strs', 'source_ui_format_icons_result.formatted']


class C08UiFormatIconsTests(unittest.TestCase):
    def test_c08_ui_format_icons_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UI.formatIcons(String) (core/src/mindustry/core/UI.java) is one of the four
        # bundled methods of N2641 (batch C8-33,
        # C8-29 SLOT-B8, Tier B,
        # the UI formats x4 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2641 ports UI.formatIcons(String), UI.formatTime(float), UI.formatAmount(long), UI.roundAmount(int)):
        #         public static String formatIcons(String s){
        # The N2641 ledger entry is shared by all four bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640).
        self.assertIn(
            'UI.formatIcons(String)',
            ledger['N2641']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2641']['source_symbols'])
        self.assertIn(
            'SourceUIState.source_ui_format_icons_state',
            ledger['N2641']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UIFormatIconsProof',
            ledger['N2641']['runtime_proof'],
        )
        for name in ['test_c08_ui_format_icons_registration', 'test_all_c08_ui_format_icons_input_evidence_is_exact', 'test_ui_format_icons_state', 'test_reference_graph_and_actual_c08_ui_format_icons']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2641']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_format_icons_state'))
        self.assertTrue(ledger['N2641']['deferred_exprs'])

    def test_all_c08_ui_format_icons_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_format_icons_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2641']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_format_icons_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # UI.formatIcons(String) (core/src/mindustry/core/UI.java)
        #         public static String formatIcons(String s){
        for line in [
'static func source_ui_format_icons_state(s: String, icon_codes: Dictionary, unicode_strs: Dictionary) -> Dictionary:',
'\treturn {"formatted": buffer if changed else s}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_ui_has_announcement_state("),
            state.index("static func source_ui_format_icons_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_format_icons(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIFormatIconsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_FORMAT_ICONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
