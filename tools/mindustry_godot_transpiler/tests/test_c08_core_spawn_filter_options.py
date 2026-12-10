import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CoreSpawnFilterOptionsProof.gd'

PROOF_KEYS = ['options_is_empty', 'options_is_array', 'options_returns_one_key_envelope', 'options_deterministic', 'options_stateless_across_calls', 'options_size_zero', 'options_fresh_array_each_call', 'options_result_has_options_key']

EXPECTED_EXPRS = ['public class CoreSpawnFilter extends GenerateFilter{', '    public FilterOption[] options(){', '        return new FilterOption[]{};']

INPUT_SYMBOLS = ['source_core_spawn_filter_options_result.options']


class C08CoreSpawnFilterOptionsTests(unittest.TestCase):
    def test_c08_core_spawn_filter_options_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CoreSpawnFilter.options()', ledger['N2671']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2671']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_core_spawn_filter_options_state', ledger['N2671']['godot_owner'])
        self.assertIn('/root/C08CoreSpawnFilterOptionsProof', ledger['N2671']['runtime_proof'])
        for name in ['test_c08_core_spawn_filter_options_registration', 'test_all_c08_core_spawn_filter_options_input_evidence_is_exact', 'test_core_spawn_filter_options_state', 'test_reference_graph_and_actual_c08_core_spawn_filter_options']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2671']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_core_spawn_filter_options_state'))
        self.assertTrue(ledger['N2671']['deferred_exprs'])

    def test_all_c08_core_spawn_filter_options_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_core_spawn_filter_options_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2671']['exact_exprs'], expr)

    def test_core_spawn_filter_options_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_clear_filter_options_state'), state_text.index('static func source_core_spawn_filter_options_state'))
        self.assertLess(state_text.index('static func source_core_spawn_filter_options_state'), state_text.index('static func source_distort_filter_options_state'))
        self.assertIn('static func source_core_spawn_filter_options_state() -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_core_spawn_filter_options(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CoreSpawnFilterOptionsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CORE_SPAWN_FILTER_OPTIONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
