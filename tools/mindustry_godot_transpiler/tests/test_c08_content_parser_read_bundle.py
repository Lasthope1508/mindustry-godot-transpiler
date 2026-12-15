import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserReadBundleProof.gd'

PROOF_KEYS = ['read_bundle_entry_name_mod', 'read_bundle_entry_name_cont', 'read_bundle_put_name_description', 'read_bundle_existing_bundle_skips_put', 'read_bundle_removes_value_keys', 'read_bundle_localized_only_on_put', 'read_bundle_no_keys_no_put', 'read_bundle_input_not_mutated']

EXPECTED_EXPRS = ['public class ContentParser{', '    private void readBundle(ContentType type, String name, JsonValue value){', '        UnlockableContent cont = allowPatching && locate(type, name) instanceof UnlockableContent ? locate(type, name) : null;', '        String entryName = cont == null ? type + "." + currentMod.name + "-" + name + "." : type + "." + cont.name + ".";', '        I18NBundle bundle = Core.bundle;', '        while(bundle.getParent() != null) bundle = bundle.getParent();', '        if(value.has("name")){', '            if(!Core.bundle.has(entryName + "name")){', '                bundle.getProperties().put(entryName + "name", value.getString("name"));', '                if(cont != null) cont.localizedName = value.getString("name");', '            }', '            value.remove("name");', '        }', '        if(value.has("description")){', '            if(!Core.bundle.has(entryName + "description")){', '                bundle.getProperties().put(entryName + "description", value.getString("description"));', '                if(cont != null) cont.description = value.getString("description");', '            }', '            value.remove("description");', '        }', '    }']

INPUT_SYMBOLS = ['source_content_parser_read_bundle_state_input.type_name', 'source_content_parser_read_bundle_state_input.name', 'source_content_parser_read_bundle_state_input.value', 'source_content_parser_read_bundle_state_input.allow_patching', 'source_content_parser_read_bundle_state_input.located', 'source_content_parser_read_bundle_state_input.current_mod_name', 'source_content_parser_read_bundle_state_input.bundle_has', 'source_content_parser_read_bundle_state_input.bundle_depth', 'source_content_parser_read_bundle_state_result.entry_name', 'source_content_parser_read_bundle_state_result.properties', 'source_content_parser_read_bundle_state_result.localized_name', 'source_content_parser_read_bundle_state_result.description', 'source_content_parser_read_bundle_state_result.value', 'source_content_parser_read_bundle_state_result.bundle_hops']


class C08ContentParserReadBundleTests(unittest.TestCase):
    def test_c08_content_parser_read_bundle_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.readBundle(ContentType, String, JsonValue)', ledger['N2788']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2788']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_read_bundle_state', ledger['N2788']['godot_owner'])
        self.assertIn('/root/C08ContentParserReadBundleProof', ledger['N2788']['runtime_proof'])
        for name in ['test_c08_content_parser_read_bundle_registration', 'test_all_c08_content_parser_read_bundle_input_evidence_is_exact', 'test_content_parser_read_bundle_state', 'test_reference_graph_and_actual_c08_content_parser_read_bundle']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2788']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_bundle_state'))
        self.assertTrue(ledger['N2788']['deferred_exprs'])

    def test_all_c08_content_parser_read_bundle_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_bundle_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2788']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_read_bundle_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_parser_state('), state_text.index('static func source_content_parser_read_bundle_state('))
        self.assertLess(state_text.index('static func source_content_parser_read_bundle_state('), state_text.index('static func source_content_parser_read_state('))
        self.assertIn('static func source_content_parser_read_bundle_state(type_name: String, name: String, value: Dictionary, allow_patching: bool, located: Variant, current_mod_name: String, bundle_has: Dictionary, bundle_depth: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_read_bundle(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserReadBundleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_READ_BUNDLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
