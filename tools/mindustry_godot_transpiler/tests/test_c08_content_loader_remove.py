import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderRemoveProof.gd'

PROOF_KEYS = ['remove_null_noop_no_call', 'remove_removed_from_seq', 'remove_name_entries_removed', 'remove_global_name_kept_if_other', 'remove_non_mappable_seq_only', 'remove_remove_content_called', 'remove_absent_still_calls', 'remove_order_preserved_shift']

EXPECTED_EXPRS = ['    public void remove(@Nullable Content content){', '        if(content == null) return;', '        var type = content.getContentType();', '        getBy(type).remove(content);', '        if(content instanceof MappableContent m){', '            getNamesBy(type).remove(m.name);', '            if(nameMap.get(m.name) == m) nameMap.remove(m.name);', '        content.removeContent();', 'public class ContentLoader{']

INPUT_SYMBOLS = ['source_content_loader_remove_input.content', 'source_content_loader_remove_input.state', 'source_content_loader_remove_result.state', 'source_content_loader_remove_result.remove_content_called']


class C08ContentLoaderRemoveTests(unittest.TestCase):
    def test_c08_content_loader_remove_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.remove(Content)', ledger['N2703']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2703']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_remove_state', ledger['N2703']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderRemoveProof', ledger['N2703']['runtime_proof'])
        for name in ['test_c08_content_loader_remove_registration', 'test_all_c08_content_loader_remove_input_evidence_is_exact', 'test_content_loader_remove_state', 'test_reference_graph_and_actual_c08_content_loader_remove']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2703']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_remove_state'))
        self.assertTrue(ledger['N2703']['deferred_exprs'])

    def test_all_c08_content_loader_remove_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_remove_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2703']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_remove_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_get_names_by_state('), state_text.index('static func source_content_loader_remove_state('))
        self.assertLess(state_text.index('static func source_content_loader_remove_state('), state_text.index('static func source_content_loader_blocks_state('))
        self.assertIn('static func source_content_loader_remove_state(content, state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_remove(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderRemoveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_REMOVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
