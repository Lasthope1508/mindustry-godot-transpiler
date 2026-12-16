import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoadProof.gd'

PROOF_KEYS = ['cl_ops_empty', 'cl_ops_is_array', 'cl_result_single_key', 'cl_repeat_empty', 'cl_ops_not_shared', 'cl_no_error_key', 'cl_result_is_dictionary', 'cl_ops_size_zero']

EXPECTED_EXPRS = ['    public void load(){}', 'public abstract class Content implements Comparable<Content>{']

INPUT_SYMBOLS = ['source_content_load_state_result.ops']


class ContentLoadTests(unittest.TestCase):
    def test_c08_content_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Content.load()', ledger['N2817']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2817']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_load_state', ledger['N2817']['godot_owner'])
        self.assertIn('/root/C08ContentLoadProof', ledger['N2817']['runtime_proof'])
        for name in ['test_c08_content_load_registration', 'test_all_c08_content_load_input_evidence_is_exact', 'test_content_load_state', 'test_reference_graph_and_actual_c08_content_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2817']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_load_state'))
        self.assertTrue(ledger['N2817']['deferred_exprs'])

    def test_all_c08_content_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/Content.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2817']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_load_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_init_state('), state_text.index('static func source_content_load_state('))
        self.assertLess(state_text.index('static func source_content_load_state('), state_text.index('static func source_content_has_errored_state('))
        self.assertIn('static func source_content_load_state() -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
