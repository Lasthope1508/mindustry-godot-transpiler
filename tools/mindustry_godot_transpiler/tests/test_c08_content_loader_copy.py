import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderCopyProof.gd'

PROOF_KEYS = ['copy_fresh_collections', 'copy_elements_shared', 'copy_refs_shared', 'copy_name_map_copied', 'copy_per_type_copied', 'copy_original_untouched', 'copy_empty_types', 'copy_result_keys']

EXPECTED_EXPRS = ['    public ContentLoader copy(){', '        var result = new ContentLoader();', '        result.initialization.addAll(initialization);', '        result.lastAdded = lastAdded;', '        result.currentMod = currentMod;', '        result.temporaryMapper = temporaryMapper;', '        result.nameMap.putAll(nameMap);', '        for(int i = 0; i < contentMap.length; i++){', '            result.contentMap[i].addAll(contentMap[i]);', '            result.contentNameMap[i].putAll(contentNameMap[i]);', '        return result;']

INPUT_SYMBOLS = ['source_content_loader_copy_input.state', 'source_content_loader_copy_result.copy']


class C08ContentLoaderCopyTests(unittest.TestCase):
    def test_c08_content_loader_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.copy()', ledger['N2747']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2747']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_copy_state', ledger['N2747']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderCopyProof', ledger['N2747']['runtime_proof'])
        for name in ['test_c08_content_loader_copy_registration', 'test_all_c08_content_loader_copy_input_evidence_is_exact', 'test_content_loader_copy_state', 'test_reference_graph_and_actual_c08_content_loader_copy']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2747']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_copy_state'))
        self.assertTrue(ledger['N2747']['deferred_exprs'])

    def test_all_c08_content_loader_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2747']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_copy_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_locales_current_locale_state('), state_text.index('static func source_content_loader_copy_state('))
        self.assertLess(state_text.index('static func source_content_loader_copy_state('), state_text.index('static func source_content_loader_log_content_state('))
        self.assertIn('static func source_content_loader_copy_state(state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
