import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsLoadSourceModuleProof.gd'

PROOF_KEYS = ['load_module_null_mod_returns_null', 'load_module_null_mod_no_delegate', 'load_module_delegates_with_scripts_root', 'load_module_validator_identity', 'load_module_result_identity', 'load_module_id_passed', 'load_module_mod_name_passed', 'load_module_ops_order']

EXPECTED_EXPRS = ['        public ModuleSource loadSource(String moduleId, Scriptable paths, Object validator) throws URISyntaxException{', '            if(currentMod == null) return null;', '            return loadSource(currentMod, moduleId, currentMod.root.child("scripts"), validator);']

INPUT_SYMBOLS = ['source_scripts_load_source_module_state_input.current_mod', 'source_scripts_load_source_module_state_input.module_id', 'source_scripts_load_source_module_state_input.validator', 'source_scripts_load_source_module_state_input.delegate_result', 'source_scripts_load_source_module_state_result.result', 'source_scripts_load_source_module_state_result.ops', 'source_scripts_load_source_module_state_result.delegate_called']


class C08ScriptsLoadSourceModuleTests(unittest.TestCase):
    def test_c08_scripts_load_source_module_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Scripts.ScriptModuleProvider.loadSource(String,Scriptable,Object)', ledger['N2823']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2823']['source_symbols'])
        self.assertIn('SourceScriptsState.source_scripts_load_source_module_state', ledger['N2823']['godot_owner'])
        self.assertIn('/root/C08ScriptsLoadSourceModuleProof', ledger['N2823']['runtime_proof'])
        for name in ['test_c08_scripts_load_source_module_registration', 'test_all_c08_scripts_load_source_module_input_evidence_is_exact', 'test_scripts_load_source_module_state', 'test_reference_graph_and_actual_c08_scripts_load_source_module']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2823']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_load_source_module_state'))
        self.assertTrue(ledger['N2823']['deferred_exprs'])

    def test_all_c08_scripts_load_source_module_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_load_source_module_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2823']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_load_source_module_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_scripts_dispose_state('), state_text.index('static func source_scripts_load_source_module_state('))
        self.assertLess(state_text.index('static func source_scripts_load_source_module_state('), state_text.index('static func source_scripts_load_source_mod_state('))
        self.assertIn('static func source_scripts_load_source_module_state(current_mod: Variant, module_id: String, validator: Variant, delegate_result: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_load_source_module(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsLoadSourceModuleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_LOAD_SOURCE_MODULE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
