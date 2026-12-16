import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsLoadSourceModProof.gd'

PROOF_KEYS = ['load_mod_plain_module_source', 'load_mod_missing_returns_null', 'load_mod_directory_short_circuit', 'load_mod_required_mod_recursion', 'load_mod_folder_fallback_recursion', 'load_mod_folder_missing_null', 'load_mod_regex_lazy_group', 'load_mod_source_mod_kept_in_uri']

EXPECTED_EXPRS = ['        private ModuleSource loadSource(LoadedMod sourceMod, String moduleId, Fi root, Object validator) throws URISyntaxException{', '            Matcher matched = directory.matcher(moduleId);', '            if(matched.find()){', '                LoadedMod required = Vars.mods.locateMod(matched.group(1));', '                String script = matched.group(2);', '                if(required == null){ // Mod not found, treat it as a folder', '                    Fi dir = root.child(matched.group(1));', '                    if(!dir.exists()) return null; // Mod and folder not found', '                    return loadSource(sourceMod, script, dir, validator);', '                currentMod = required;', '                return loadSource(sourceMod, script, required.root.child("scripts"), validator);', '            Fi module = root.child(moduleId + ".js");', '            if(!module.exists() || module.isDirectory()) return null;', '            return new ModuleSource(module.reader(Vars.bufferSize), new URI(sourceMod.name + "/" + moduleId + ".js"), root.file().toURI(), validator);']

INPUT_SYMBOLS = ['source_scripts_load_source_mod_state_input.source_mod_name', 'source_scripts_load_source_mod_state_input.module_id', 'source_scripts_load_source_mod_state_input.root_path', 'source_scripts_load_source_mod_state_input.root_uri', 'source_scripts_load_source_mod_state_input.validator', 'source_scripts_load_source_mod_state_input.required_mod', 'source_scripts_load_source_mod_state_input.dir_exists', 'source_scripts_load_source_mod_state_input.recursive_result', 'source_scripts_load_source_mod_state_input.module_exists', 'source_scripts_load_source_mod_state_input.module_is_directory', 'source_scripts_load_source_mod_state_result.result', 'source_scripts_load_source_mod_state_result.ops', 'source_scripts_load_source_mod_state_result.matched', 'source_scripts_load_source_mod_state_result.group1', 'source_scripts_load_source_mod_state_result.group2', 'source_scripts_load_source_mod_state_result.locate_checked', 'source_scripts_load_source_mod_state_result.is_directory_checked', 'source_scripts_load_source_mod_state_result.current_mod_changed', 'source_scripts_load_source_mod_state_result.current_mod_after']


class C08ScriptsLoadSourceModTests(unittest.TestCase):
    def test_c08_scripts_load_source_mod_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object)', ledger['N2823']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2823']['source_symbols'])
        self.assertIn('SourceScriptsState.source_scripts_load_source_mod_state', ledger['N2823']['godot_owner'])
        self.assertIn('/root/C08ScriptsLoadSourceModProof', ledger['N2823']['runtime_proof'])
        for name in ['test_c08_scripts_load_source_mod_registration', 'test_all_c08_scripts_load_source_mod_input_evidence_is_exact', 'test_scripts_load_source_mod_state', 'test_reference_graph_and_actual_c08_scripts_load_source_mod']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2823']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_load_source_mod_state'))
        self.assertTrue(ledger['N2823']['deferred_exprs'])

    def test_all_c08_scripts_load_source_mod_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_load_source_mod_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2823']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_load_source_mod_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_scripts_load_source_module_state('), state_text.index('static func source_scripts_load_source_mod_state('))
        self.assertIn('static func source_scripts_load_source_mod_state(source_mod_name: String, module_id: String, root_path: String, root_uri: String, validator: Variant, required_mod: Variant, dir_exists: bool, recursive_result: Variant, module_exists: bool, module_is_directory: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_load_source_mod(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsLoadSourceModProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_LOAD_SOURCE_MOD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
