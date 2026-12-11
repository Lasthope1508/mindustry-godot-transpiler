import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderHandleMappableContentProof.gd'

PROOF_KEYS = ['handle_mappable_put_both_maps', 'handle_mappable_duplicate_throws_message', 'handle_mappable_duplicate_peek_popped', 'handle_mappable_duplicate_non_peek_kept', 'handle_mappable_mod_assigned', 'handle_mappable_source_file_defaulted', 'handle_mappable_source_file_kept', 'handle_mappable_null_mod_minfo_untouched']

EXPECTED_EXPRS = ['    public void handleMappableContent(MappableContent content){', '        if(contentNameMap[content.getContentType().ordinal()].containsKey(content.name)){', '            var list = contentMap[content.getContentType().ordinal()];', '            if(list.size > 0 && list.peek() == content){', '            throw new IllegalArgumentException("Two content objects defined with the same name: \'" + content.name + "\'");', '            content.minfo.mod = currentMod;', '                content.minfo.sourceFile = new Fi(content.name);', '        contentNameMap[content.getContentType().ordinal()].put(content.name, content);', '        nameMap.put(content.name, content);', 'public class ContentLoader{']

INPUT_SYMBOLS = ['source_content_loader_handle_mappable_content_input.content', 'source_content_loader_handle_mappable_content_input.state', 'source_content_loader_handle_mappable_content_result.state', 'source_content_loader_handle_mappable_content_result.error']


class C08ContentLoaderHandleMappableContentTests(unittest.TestCase):
    def test_c08_content_loader_handle_mappable_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.handleMappableContent(MappableContent)', ledger['N2703']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2703']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_handle_mappable_content_state', ledger['N2703']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderHandleMappableContentProof', ledger['N2703']['runtime_proof'])
        for name in ['test_c08_content_loader_handle_mappable_content_registration', 'test_all_c08_content_loader_handle_mappable_content_input_evidence_is_exact', 'test_content_loader_handle_mappable_content_state', 'test_reference_graph_and_actual_c08_content_loader_handle_mappable_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2703']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_handle_mappable_content_state'))
        self.assertTrue(ledger['N2703']['deferred_exprs'])

    def test_all_c08_content_loader_handle_mappable_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_handle_mappable_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2703']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_handle_mappable_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_transform_name_state('), state_text.index('static func source_content_loader_handle_mappable_content_state('))
        self.assertLess(state_text.index('static func source_content_loader_handle_mappable_content_state('), state_text.index('static func source_content_loader_set_temporary_mapper_state('))
        self.assertIn('static func source_content_loader_handle_mappable_content_state(content: Dictionary, state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_handle_mappable_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderHandleMappableContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_HANDLE_MAPPABLE_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
