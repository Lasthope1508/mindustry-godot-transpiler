import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadRunCompareToProof.gd'

PROOF_KEYS = ['equal_runs_compare_zero', 'mod_name_decides_negative', 'mod_name_decides_positive', 'file_name_breaks_tie', 'prefix_shorter_is_negative', 'char_difference_is_exact', 'compare_to_deterministic', 'compare_to_stateless_across_calls']

EXPECTED_EXPRS = ['        class LoadRun implements Comparable<LoadRun>{', '            public int compareTo(LoadRun l){', '                int mod = this.mod.name.compareTo(l.mod.name);', '                if(mod != 0) return mod;', '                return this.file.name().compareTo(l.file.name());']

INPUT_SYMBOLS = ['source_mods_load_run_compare_to_input.mod_name', 'source_mods_load_run_compare_to_input.other_mod_name', 'source_mods_load_run_compare_to_input.file_name', 'source_mods_load_run_compare_to_input.other_file_name', 'source_mods_load_run_compare_to_result.compare_to']


class C08ModsLoadRunCompareToTests(unittest.TestCase):
    def test_c08_mods_load_run_compare_to_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.LoadRun.compareTo(LoadRun)', ledger['N2671']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2671']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_load_run_compare_to_state', ledger['N2671']['godot_owner'])
        self.assertIn('/root/C08ModsLoadRunCompareToProof', ledger['N2671']['runtime_proof'])
        for name in ['test_c08_mods_load_run_compare_to_registration', 'test_all_c08_mods_load_run_compare_to_input_evidence_is_exact', 'test_mods_load_run_compare_to_state', 'test_reference_graph_and_actual_c08_mods_load_run_compare_to']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2671']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_run_compare_to_state'))
        self.assertTrue(ledger['N2671']['deferred_exprs'])

    def test_all_c08_mods_load_run_compare_to_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_run_compare_to_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2671']['exact_exprs'], expr)

    def test_mods_load_run_compare_to_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mod_meta_to_string_state'), state_text.index('static func source_mods_load_run_compare_to_state'))
        self.assertIn('static func source_mods_load_run_compare_to_state(mod_name: String, file_name: String, other_mod_name: String, other_file_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_run_compare_to(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadRunCompareToProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_RUN_COMPARE_TO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
