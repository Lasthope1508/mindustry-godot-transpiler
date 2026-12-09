import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCEFILETREESTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceFileTreeState.gd'
C08FILETREERESOLVEPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FileTreeResolveProof.gd'

PROOF_KEYS = [
    "file_tree_resolve_returns_path",
    "file_tree_resolve_returns_null",
    "file_tree_resolve_returns_one_key_envelope",
    "file_tree_resolve_result_has_file_key",
    "file_tree_resolve_path_is_string",
    "file_tree_resolve_null_is_nil",
    "file_tree_resolve_deterministic",
    "file_tree_resolve_stateless_across_calls",
]

EXPECTED_EXPRS = [
    "    public Fi resolve(String fileName){",
    "        return get(fileName);",
    "public class FileTree implements FileHandleResolver{",
]

INPUT_SYMBOLS = [
    "source_file_tree_resolve_state_input.resolved_path",
    "source_file_tree_resolve_state_result.file",
]


class C08FileTreeResolveTests(unittest.TestCase):
    def test_c08_file_tree_resolve_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # FileTree.resolve(String) is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'FileTree.resolve(String)',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceFileTreeState.source_file_tree_resolve_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08FileTreeResolveProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_file_tree_resolve_registration',
            'test_all_c08_file_tree_resolve_input_evidence_is_exact',
            'test_file_tree_resolve_state',
            'test_reference_graph_and_actual_c08_file_tree_resolve',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_resolve_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_file_tree_resolve_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_resolve_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/FileTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_file_tree_resolve_state(self):
        state = SOURCEFILETREESTATE_STATE.read_text(encoding='utf-8')
        #     public Fi resolve(String fileName){
        #         return get(fileName);
        #     }
        self.assertIn('static func source_file_tree_resolve_state(resolved_path) -> Dictionary:', state)
        self.assertIn('return {"file": resolved_path}', state)
        self.assertLess(
            state.index('static func source_file_tree_get_state('),
            state.index('static func source_file_tree_resolve_state('),
        )
        proof = C08FILETREERESOLVEPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_file_tree_resolve(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FileTreeResolveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILE_TREE_RESOLVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
