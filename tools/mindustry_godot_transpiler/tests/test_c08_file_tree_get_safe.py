import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceFileTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FileTreeGetSafeProof.gd'

PROOF_KEYS = ['stored_exact', 'stored_slash_prefix', 'exact_beats_slash', 'stored_beats_headless', 'headless_when_null_unsafe', 'internal_when_safe', 'internal_when_files_present', 'miss_falls_to_internal']

EXPECTED_EXPRS = ['    public Fi get(String path, boolean safe){', '        if(files.containsKey(path)){', '            return files.get(path);', '        }else if(files.containsKey("/" + path)){', '            return files.get("/" + path);', '        }else if(Core.files == null && !safe){ //headless', '            return Fi.get(path);', '            return Core.files.internal(path);', 'public class FileTree implements FileHandleResolver{']

INPUT_SYMBOLS = ['source_file_tree_get_safe_input.files', 'source_file_tree_get_safe_input.path', 'source_file_tree_get_safe_input.safe', 'source_file_tree_get_safe_input.core_files_null', 'source_file_tree_get_safe_result.file', 'source_file_tree_get_safe_result.kind']


class C08FileTreeGetSafeTests(unittest.TestCase):
    def test_c08_file_tree_get_safe_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FileTree.get(String, boolean)', ledger['N2719']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2719']['source_symbols'])
        self.assertIn('SourceFileTreeState.source_file_tree_get_safe_state', ledger['N2719']['godot_owner'])
        self.assertIn('/root/C08FileTreeGetSafeProof', ledger['N2719']['runtime_proof'])
        for name in ['test_c08_file_tree_get_safe_registration', 'test_all_c08_file_tree_get_safe_input_evidence_is_exact', 'test_file_tree_get_safe_state', 'test_reference_graph_and_actual_c08_file_tree_get_safe']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2719']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_get_safe_state'))
        self.assertTrue(ledger['N2719']['deferred_exprs'])

    def test_all_c08_file_tree_get_safe_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_get_safe_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/FileTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2719']['exact_exprs'], expr)

    def test_file_tree_get_safe_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_file_tree_get_state('), state_text.index('static func source_file_tree_get_safe_state('))
        self.assertLess(state_text.index('static func source_file_tree_get_safe_state('), state_text.index('static func source_file_tree_resolve_state('))
        self.assertIn('static func source_file_tree_get_safe_state(files: Dictionary, path: String, safe: bool, core_files_null: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_file_tree_get_safe(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FileTreeGetSafeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILE_TREE_GET_SAFE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
