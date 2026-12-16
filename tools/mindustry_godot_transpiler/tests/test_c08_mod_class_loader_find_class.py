import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModClassLoaderFindClassProof.gd'

PROOF_KEYS = ['find_class_first_child_wins', 'find_class_second_child_after_throw', 'find_class_in_child_guard', 'find_class_no_children_fresh_throw', 'find_class_last_error_rethrown', 'find_class_finally_resets_flag', 'find_class_result_identity', 'find_class_size_snapshot_order']

EXPECTED_EXPRS = ['    protected Class<?> findClass(String name) throws ClassNotFoundException{', '        if(inChild.get()){', '            inChild.set(false);', '            throw new ClassNotFoundException(name);', '        ClassNotFoundException last = null;', '        int size = children.size;', '        for(int i = 0; i < size; i++){', '                    inChild.set(true);', '                    return children.get(i).loadClass(name);', '                    inChild.set(false);', '            }catch(ClassNotFoundException e){', '                last = e;', '        throw (last == null ? new ClassNotFoundException(name) : last);']

INPUT_SYMBOLS = ['source_mod_class_loader_find_class_state_input.name', 'source_mod_class_loader_find_class_state_input.in_child', 'source_mod_class_loader_find_class_state_input.children', 'source_mod_class_loader_find_class_state_result.result', 'source_mod_class_loader_find_class_state_result.ops', 'source_mod_class_loader_find_class_state_result.throws', 'source_mod_class_loader_find_class_state_result.error_message', 'source_mod_class_loader_find_class_state_result.error_token', 'source_mod_class_loader_find_class_state_result.in_child_after']


class C08ModClassLoaderFindClassTests(unittest.TestCase):
    def test_c08_mod_class_loader_find_class_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ModClassLoader.findClass(String)', ledger['N2823']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2823']['source_symbols'])
        self.assertIn('SourceModsState.source_mod_class_loader_find_class_state', ledger['N2823']['godot_owner'])
        self.assertIn('/root/C08ModClassLoaderFindClassProof', ledger['N2823']['runtime_proof'])
        for name in ['test_c08_mod_class_loader_find_class_registration', 'test_all_c08_mod_class_loader_find_class_input_evidence_is_exact', 'test_mod_class_loader_find_class_state', 'test_reference_graph_and_actual_c08_mod_class_loader_find_class']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2823']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_class_loader_find_class_state'))
        self.assertTrue(ledger['N2823']['deferred_exprs'])

    def test_all_c08_mod_class_loader_find_class_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_class_loader_find_class_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ModClassLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2823']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_class_loader_find_class_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mod_class_loader_add_child_state('), state_text.index('static func source_mod_class_loader_find_class_state('))
        self.assertLess(state_text.index('static func source_mod_class_loader_find_class_state('), state_text.index('static func source_class_loader_closer_close_state('))
        self.assertIn('static func source_mod_class_loader_find_class_state(name: String, in_child: bool, children: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_class_loader_find_class(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModClassLoaderFindClassProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_CLASS_LOADER_FIND_CLASS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
