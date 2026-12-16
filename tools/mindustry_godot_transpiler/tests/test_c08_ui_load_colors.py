import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UILoadColorsProof.gd'

PROOF_KEYS = ['lc_put_order', 'lc_accent_and_stat', 'lc_unlaunched_hex', 'lc_highlight_lerp', 'lc_negstat', 'lc_overwrites_existing', 'lc_other_keys_kept', 'lc_input_not_mutated']

EXPECTED_EXPRS = ['    public static void loadColors(){', '        Colors.put("accent", Pal.accent);', '        Colors.put("unlaunched", Color.valueOf("8982ed"));', '        Colors.put("highlight", Pal.accent.cpy().lerp(Color.white, 0.3f));', '        Colors.put("negstat", Pal.negativeStat);']

INPUT_SYMBOLS = ['source_ui_load_colors_state_input.colors', 'source_ui_load_colors_state_input.accent', 'source_ui_load_colors_state_input.stat', 'source_ui_load_colors_state_input.negative_stat', 'source_ui_load_colors_state_result.colors', 'source_ui_load_colors_state_result.ops']


class UiLoadColorsTests(unittest.TestCase):
    def test_c08_ui_load_colors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.loadColors()', ledger['N2815']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2815']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_load_colors_state', ledger['N2815']['godot_owner'])
        self.assertIn('/root/C08UILoadColorsProof', ledger['N2815']['runtime_proof'])
        for name in ['test_c08_ui_load_colors_registration', 'test_all_c08_ui_load_colors_input_evidence_is_exact', 'test_ui_load_colors_state', 'test_reference_graph_and_actual_c08_ui_load_colors']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2815']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_load_colors_state'))
        self.assertTrue(ledger['N2815']['deferred_exprs'])

    def test_all_c08_ui_load_colors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_load_colors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2815']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_load_colors_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_ui_load_colors_state('), state_text.index('static func source_ui_get_dependencies_state('))
        self.assertIn('static func source_ui_load_colors_state(colors: Dictionary, accent: Color, stat: Color, negative_stat: Color) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_load_colors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UILoadColorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_LOAD_COLORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
