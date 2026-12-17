import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateFilterRandomizeProof.gd'

PROOF_KEYS = ['randomize_sets_seed', 'randomize_bound', 'randomize_zero', 'randomize_max_inclusive', 'randomize_keys', 'randomize_replaces', 'randomize_negative_passthrough', 'randomize_idempotent_value']

EXPECTED_EXPRS = ['    public void randomize(){', '        seed = Mathf.random(999999999);', '    }']

INPUT_SYMBOLS = ['source_generate_filter_randomize_state_input.random_value', 'source_generate_filter_randomize_state_result.seed', 'source_generate_filter_randomize_state_result.random_bound']


class C08GenerateFilterRandomizeTests(unittest.TestCase):
    def test_c08_generate_filter_randomize_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GenerateFilter.randomize()', ledger['N2829']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2829']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_generate_filter_randomize_state', ledger['N2829']['godot_owner'])
        self.assertIn('/root/C08GenerateFilterRandomizeProof', ledger['N2829']['runtime_proof'])
        for name in ['test_c08_generate_filter_randomize_registration', 'test_all_c08_generate_filter_randomize_input_evidence_is_exact', 'test_generate_filter_randomize_state', 'test_reference_graph_and_actual_c08_generate_filter_randomize']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2829']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_randomize_state'))
        self.assertTrue(ledger['N2829']['deferred_exprs'])

    def test_all_c08_generate_filter_randomize_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_randomize_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2829']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_filter_randomize_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_generate_filter_randomize_state(random_value: int) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_filter_option_toggle_build_state("),
            state.index("static func source_generate_filter_randomize_state("),
        )
        self.assertLess(
            state.index("static func source_generate_filter_randomize_state("),
            state.index("static func source_generate_filter_noise_offset_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_filter_randomize(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateFilterRandomizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_FILTER_RANDOMIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
