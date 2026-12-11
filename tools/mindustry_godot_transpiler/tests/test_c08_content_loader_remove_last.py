import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderRemoveLastProof.gd'

PROOF_KEYS = ['remove_last_null_last_added_noop', 'remove_last_peek_match_popped', 'remove_last_peek_mismatch_noop', 'remove_last_mappable_name_entry_removed', 'remove_last_global_name_map_kept', 'remove_last_last_added_not_cleared', 'remove_last_empty_seq_error', 'remove_last_other_type_seq_untouched']

EXPECTED_EXPRS = ['    public void removeLast(){', '        if(lastAdded != null && contentMap[lastAdded.getContentType().ordinal()].peek() == lastAdded){', '            contentMap[lastAdded.getContentType().ordinal()].pop();', '            if(lastAdded instanceof MappableContent c){', '                contentNameMap[lastAdded.getContentType().ordinal()].remove(c.name);', 'public class ContentLoader{']

INPUT_SYMBOLS = ['source_content_loader_remove_last_input.state', 'source_content_loader_remove_last_result.state', 'source_content_loader_remove_last_result.removed', 'source_content_loader_remove_last_result.error']


class C08ContentLoaderRemoveLastTests(unittest.TestCase):
    def test_c08_content_loader_remove_last_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.removeLast()', ledger['N2703']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2703']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_remove_last_state', ledger['N2703']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderRemoveLastProof', ledger['N2703']['runtime_proof'])
        for name in ['test_c08_content_loader_remove_last_registration', 'test_all_c08_content_loader_remove_last_input_evidence_is_exact', 'test_content_loader_remove_last_state', 'test_reference_graph_and_actual_c08_content_loader_remove_last']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2703']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_remove_last_state'))
        self.assertTrue(ledger['N2703']['deferred_exprs'])

    def test_all_c08_content_loader_remove_last_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_remove_last_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2703']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_remove_last_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_get_last_added_state('), state_text.index('static func source_content_loader_remove_last_state('))
        self.assertLess(state_text.index('static func source_content_loader_remove_last_state('), state_text.index('static func source_content_loader_handle_content_state('))
        self.assertIn('static func source_content_loader_remove_last_state(state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_remove_last(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderRemoveLastProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_REMOVE_LAST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
