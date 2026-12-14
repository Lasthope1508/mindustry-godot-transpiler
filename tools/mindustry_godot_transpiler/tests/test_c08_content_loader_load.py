import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderLoadProof.gd'

PROOF_KEYS = ['content_loader_load_ops', 'content_loader_load_icon_first', 'content_loader_load_load_second', 'content_loader_load_op_count', 'content_loader_load_keys', 'content_loader_load_repeatable', 'content_loader_load_op_is_array', 'content_loader_load_not_empty']

EXPECTED_EXPRS = ['        initialize(Content::loadIcon);', '        initialize(Content::load);']

INPUT_SYMBOLS = ['source_content_loader_load_state_result.ops']


class C08ContentLoaderLoadTests(unittest.TestCase):
    def test_c08_content_loader_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.load()', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_load_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderLoadProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_content_loader_load_registration', 'test_all_c08_content_loader_load_input_evidence_is_exact', 'test_content_loader_load_state', 'test_reference_graph_and_actual_c08_content_loader_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_load_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_content_loader_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_content_loader_load_state() -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_content_loader_load_state("),
            state.index("static func source_content_loader_get_last_added_state("),
        )
        self.assertLess(
            state.index("static func source_content_loader_init_state("),
            state.index("static func source_content_loader_load_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
