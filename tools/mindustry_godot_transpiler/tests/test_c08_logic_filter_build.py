import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicFilterBuildProof.gd'

PROOF_KEYS = ['logic_build_button_op', 'logic_build_label', 'logic_build_handler', 'logic_build_null_code', 'logic_build_keys', 'logic_build_ops_count', 'logic_build_handler_setter', 'logic_build_code_passthrough']

EXPECTED_EXPRS = ['                @Override', '                public void build(Table table){', '                    table.button(b -> b.image(Icon.pencil).size(iconSmall), () -> {', '                        ui.logic.show(code, null, true, code -> LogicFilter.this.code = code);', '                    }).pad(4).margin(12f);', '                    table.add("@filter.option.code");', '                }']

INPUT_SYMBOLS = ['source_logic_filter_build_state_input.code', 'source_logic_filter_build_state_result.ops', 'source_logic_filter_build_state_result.handler_ops']


class C08LogicFilterBuildTests(unittest.TestCase):
    def test_c08_logic_filter_build_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('LogicFilter.build(Table)', ledger['N2850']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2850']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_logic_filter_build_state', ledger['N2850']['godot_owner'])
        self.assertIn('/root/C08LogicFilterBuildProof', ledger['N2850']['runtime_proof'])
        for name in ['test_c08_logic_filter_build_registration', 'test_all_c08_logic_filter_build_input_evidence_is_exact', 'test_logic_filter_build_state', 'test_reference_graph_and_actual_c08_logic_filter_build']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2850']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_logic_filter_build_state'))
        self.assertTrue(ledger['N2850']['deferred_exprs'])

    def test_all_c08_logic_filter_build_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_logic_filter_build_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/LogicFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2850']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_filter_build_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_logic_filter_build_state(code: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_filter_option_toggle_build_state('),
            state.index('static func source_logic_filter_build_state(code: Variant) -'),
        )
        self.assertLess(
            state.index('static func source_logic_filter_build_state(code: Variant) -'),
            state.index('static func source_generate_filter_randomize_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_filter_build(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicFilterBuildProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_FILTER_BUILD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
