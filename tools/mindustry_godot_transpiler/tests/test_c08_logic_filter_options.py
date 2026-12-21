import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicFilterOptionsProof.gd'

PROOF_KEYS = ['count_two', 'code_option_first', 'pencil_button', 'dialog_args', 'code_label', 'toggle_loop', 'loop_value', 'null_code']

EXPECTED_EXPRS = ['            new FilterOption(){', '                    table.button(b -> b.image(Icon.pencil).size(iconSmall), () -> {', '                        ui.logic.show(code, null, true, code -> LogicFilter.this.code = code);', '                    }).pad(4).margin(12f);', '            new ToggleOption("loop", () -> loop, f -> loop = f)']

INPUT_SYMBOLS = ['source_logic_filter_options_state_input.code', 'source_logic_filter_options_state_input.loop', 'source_logic_filter_options_state_result.options', 'source_logic_filter_options_state_result.count']


class C08LogicFilterOptionsTests(unittest.TestCase):
    def test_c08_logic_filter_options_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('LogicFilter.options()', ledger['N2873']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2873']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_logic_filter_options_state', ledger['N2873']['godot_owner'])
        self.assertIn('/root/C08LogicFilterOptionsProof', ledger['N2873']['runtime_proof'])
        for name in ['test_c08_logic_filter_options_registration', 'test_all_c08_logic_filter_options_input_evidence_is_exact', 'test_logic_filter_options_state', 'test_reference_graph_and_actual_c08_logic_filter_options']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2873']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_logic_filter_options_state'))
        self.assertTrue(ledger['N2873']['deferred_exprs'])

    def test_all_c08_logic_filter_options_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_logic_filter_options_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/LogicFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2873']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_filter_options_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_logic_filter_options_state(', state)
        self.assertLess(state.index('static func source_enemy_spawn_filter_options_state('), state.index('static func source_logic_filter_options_state('))
        self.assertLess(state.index('static func source_logic_filter_options_state('), state.index('static func source_median_filter_options_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_filter_options(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicFilterOptionsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_FILTER_OPTIONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
