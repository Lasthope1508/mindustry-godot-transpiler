import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderCreateModContentProof.gd'

PROOF_KEYS = ['content_loader_create_mod_content_ops', 'content_loader_create_mod_content_loaded', 'content_loader_create_mod_content_null_mods_noop', 'content_loader_create_mod_content_keys', 'content_loader_create_mod_content_repeatable', 'content_loader_create_mod_content_op_is_array', 'content_loader_create_mod_content_single_op', 'content_loader_create_mod_content_op_name']

EXPECTED_EXPRS = ['    public void createModContent(){', '        if(mods != null){', '            mods.loadContent();']

INPUT_SYMBOLS = ['source_content_loader_create_mod_content_state_input.mods_present', 'source_content_loader_create_mod_content_state_result.ops', 'source_content_loader_create_mod_content_state_result.loaded']


class C08ContentLoaderCreateModContentTests(unittest.TestCase):
    def test_c08_content_loader_create_mod_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.createModContent()', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_create_mod_content_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderCreateModContentProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_content_loader_create_mod_content_registration', 'test_all_c08_content_loader_create_mod_content_input_evidence_is_exact', 'test_content_loader_create_mod_content_state', 'test_reference_graph_and_actual_c08_content_loader_create_mod_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_create_mod_content_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_content_loader_create_mod_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_create_mod_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_create_mod_content_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_content_loader_create_mod_content_state(mods_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_content_loader_create_mod_content_state("),
            state.index("static func source_content_loader_log_content_state("),
        )
        self.assertLess(
            state.index("static func source_content_loader_copy_state("),
            state.index("static func source_content_loader_create_mod_content_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_create_mod_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderCreateModContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_CREATE_MOD_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
