import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserResolveWarnProof.gd'

PROOF_KEYS = ['resolve_warn_empty_base_def', 'resolve_warn_capitalize_key', 'resolve_warn_mapped_hit', 'resolve_warn_for_name', 'resolve_warn_main_loader', 'resolve_warn_default_warns', 'resolve_warn_no_warn_flag', 'resolve_warn_not_found_throws']

EXPECTED_EXPRS = ['public class ContentParser{', '    <T> Class<T> resolve(String base, Class<T> def, boolean warn){', '        //no base class specified', '        if((base == null || base.isEmpty()) && def != null) return def;', '', '        //return mapped class if found in the global map', '        var out = ClassMap.classes.get(!base.isEmpty() && Character.isLowerCase(base.charAt(0)) ? Strings.capitalize(base) : base);', '        if(out != null) return (Class<T>)out;', '        //try to resolve it as a raw class name', "        if(base.indexOf('.') != -1 && allowClassResolution){", '            try{', '                return (Class<T>)Class.forName(base);', '            }catch(Exception ignored){', '                //try to use mod class loader', '                try{', '                    return (Class<T>)Class.forName(base, true, mods.mainLoader());', '                }catch(Exception ignore){}', '            }', '        }', '', '        if(def != null){', '            if(warn) warn("[@] No type \'" + base + "\' found, defaulting to type \'" + def.getSimpleName() + "\'", currentFile != null ? currentFile : currentMod != null ? currentMod.name : "");', '            return def;', '        }', '        throw new IllegalArgumentException("Type not found: " + base);', '    }']

INPUT_SYMBOLS = ['source_content_parser_resolve_warn_state_input.base', 'source_content_parser_resolve_warn_state_input.def', 'source_content_parser_resolve_warn_state_input.warn', 'source_content_parser_resolve_warn_state_input.classes', 'source_content_parser_resolve_warn_state_input.allow_class_resolution', 'source_content_parser_resolve_warn_state_input.for_name', 'source_content_parser_resolve_warn_state_input.main_loader_for_name', 'source_content_parser_resolve_warn_state_input.current_file', 'source_content_parser_resolve_warn_state_input.current_mod_name', 'source_content_parser_resolve_warn_state_result.resolved', 'source_content_parser_resolve_warn_state_result.throws', 'source_content_parser_resolve_warn_state_result.error_message', 'source_content_parser_resolve_warn_state_result.key', 'source_content_parser_resolve_warn_state_result.ops']


class C08ContentParserResolveWarnTests(unittest.TestCase):
    def test_c08_content_parser_resolve_warn_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.resolve(String, Class<T>, boolean)', ledger['N2807']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2807']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_resolve_warn_state', ledger['N2807']['godot_owner'])
        self.assertIn('/root/C08ContentParserResolveWarnProof', ledger['N2807']['runtime_proof'])
        for name in ['test_c08_content_parser_resolve_warn_registration', 'test_all_c08_content_parser_resolve_warn_input_evidence_is_exact', 'test_content_parser_resolve_warn_state', 'test_reference_graph_and_actual_c08_content_parser_resolve_warn']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2807']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_resolve_warn_state'))
        self.assertTrue(ledger['N2807']['deferred_exprs'])

    def test_all_c08_content_parser_resolve_warn_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_resolve_warn_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2807']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_resolve_warn_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_resolve_def_state('), state_text.index('static func source_content_parser_resolve_warn_state('))
        self.assertLess(state_text.index('static func source_content_parser_resolve_warn_state('), state_text.index('static func source_content_parser_warn_state('))
        self.assertIn('static func source_content_parser_resolve_warn_state(base: Variant, def: Variant, warn: bool, classes: Dictionary, allow_class_resolution: bool, for_name: Dictionary, main_loader_for_name: Dictionary, current_file: Variant, current_mod_name: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_resolve_warn(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserResolveWarnProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_RESOLVE_WARN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
