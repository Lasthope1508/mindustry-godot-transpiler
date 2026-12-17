import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FilterOptionSliderDisplayProof.gd'

PROOF_KEYS = ['slider_display_sets_true', 'slider_display_returns_same', 'slider_display_already_true', 'slider_display_keeps_fields', 'slider_display_mutates_in_place', 'slider_display_keys', 'slider_display_false_to_true', 'slider_display_idempotent']

EXPECTED_EXPRS = ['        public SliderOption display(){', '            display = true;', '            return this;', '        }']

INPUT_SYMBOLS = ['source_filter_option_slider_display_state_input.option', 'source_filter_option_slider_display_state_result.option', 'source_filter_option_slider_display_state_result.display']


class C08FilterOptionSliderDisplayTests(unittest.TestCase):
    def test_c08_filter_option_slider_display_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FilterOption.SliderOption.display()', ledger['N2828']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2828']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_filter_option_slider_display_state', ledger['N2828']['godot_owner'])
        self.assertIn('/root/C08FilterOptionSliderDisplayProof', ledger['N2828']['runtime_proof'])
        for name in ['test_c08_filter_option_slider_display_registration', 'test_all_c08_filter_option_slider_display_input_evidence_is_exact', 'test_filter_option_slider_display_state', 'test_reference_graph_and_actual_c08_filter_option_slider_display']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2828']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_filter_option_slider_display_state'))
        self.assertTrue(ledger['N2828']['deferred_exprs'])

    def test_all_c08_filter_option_slider_display_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_filter_option_slider_display_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/FilterOption.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2828']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_filter_option_slider_display_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_filter_option_slider_display_state(option: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_river_noise_filter_apply_state("),
            state.index("static func source_filter_option_slider_display_state("),
        )
        self.assertLess(
            state.index("static func source_filter_option_slider_display_state("),
            state.index("static func source_filter_option_slider_build_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_filter_option_slider_display(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FilterOptionSliderDisplayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILTER_OPTION_SLIDER_DISPLAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
