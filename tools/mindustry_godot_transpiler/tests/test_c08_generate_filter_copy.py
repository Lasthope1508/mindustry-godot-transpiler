import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateFilterCopyProof.gd'

PROOF_KEYS = ['shallow_copy', 'top_level_independent', 'nested_shared', 'empty_fields', 'throw_wraps', 'throw_message', 'throw_cause', 'completed_flags']

EXPECTED_EXPRS = ['    public GenerateFilter copy(){', '            return (GenerateFilter) clone();', '        }catch(CloneNotSupportedException disgrace){', '            throw new RuntimeException("java is the best language", disgrace);']

INPUT_SYMBOLS = ['source_generate_filter_copy_state_input.fields', 'source_generate_filter_copy_state_input.clone_throws', 'source_generate_filter_copy_state_result.copy', 'source_generate_filter_copy_state_result.shallow', 'source_generate_filter_copy_state_result.completed', 'source_generate_filter_copy_state_result.error', 'source_generate_filter_copy_state_result.cause']


class C08GenerateFilterCopyTests(unittest.TestCase):
    def test_c08_generate_filter_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GenerateFilter.copy()', ledger['N2873']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2873']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_generate_filter_copy_state', ledger['N2873']['godot_owner'])
        self.assertIn('/root/C08GenerateFilterCopyProof', ledger['N2873']['runtime_proof'])
        for name in ['test_c08_generate_filter_copy_registration', 'test_all_c08_generate_filter_copy_input_evidence_is_exact', 'test_generate_filter_copy_state', 'test_reference_graph_and_actual_c08_generate_filter_copy']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2873']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_copy_state'))
        self.assertTrue(ledger['N2873']['deferred_exprs'])

    def test_all_c08_generate_filter_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2873']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_filter_copy_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_generate_filter_copy_state(', state)
        self.assertLess(state.index('static func source_generate_filter_chance_state('), state.index('static func source_generate_filter_copy_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_filter_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateFilterCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_FILTER_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
