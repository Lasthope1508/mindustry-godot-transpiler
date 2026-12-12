import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceFileTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FileTreeAddFileProof.gd'

PROOF_KEYS = ['add_new_entry', 'backslash_normalized', 'multiple_backslashes', 'overwrite_existing', 'other_entries_kept', 'empty_path_key', 'input_not_mutated', 'result_is_new_dict']

EXPECTED_EXPRS = ['    public void addFile(String path, Fi f){', "        files.put(path.replace('\\\\', '/'), f);", '    private ObjectMap<String, Fi> files = new ObjectMap<>();', 'public class FileTree implements FileHandleResolver{']

INPUT_SYMBOLS = ['source_file_tree_add_file_input.files', 'source_file_tree_add_file_input.path', 'source_file_tree_add_file_input.file', 'source_file_tree_add_file_result.files']


class C08FileTreeAddFileTests(unittest.TestCase):
    def test_c08_file_tree_add_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FileTree.addFile(String, Fi)', ledger['N2719']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2719']['source_symbols'])
        self.assertIn('SourceFileTreeState.source_file_tree_add_file_state', ledger['N2719']['godot_owner'])
        self.assertIn('/root/C08FileTreeAddFileProof', ledger['N2719']['runtime_proof'])
        for name in ['test_c08_file_tree_add_file_registration', 'test_all_c08_file_tree_add_file_input_evidence_is_exact', 'test_file_tree_add_file_state', 'test_reference_graph_and_actual_c08_file_tree_add_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2719']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_add_file_state'))
        self.assertTrue(ledger['N2719']['deferred_exprs'])

    def test_all_c08_file_tree_add_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_add_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/FileTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2719']['exact_exprs'], expr)

    def test_file_tree_add_file_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_file_tree_add_file_state('), state_text.index('static func source_file_tree_get_state('))
        self.assertIn('static func source_file_tree_add_file_state(files: Dictionary, path: String, file: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_file_tree_add_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FileTreeAddFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILE_TREE_ADD_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
