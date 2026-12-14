import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ClassLoaderCloserCloseProof.gd'

PROOF_KEYS = ['class_loader_closer_url_closes', 'class_loader_closer_non_url_noop', 'class_loader_closer_null_noop', 'class_loader_closer_identity', 'class_loader_closer_single_op', 'class_loader_closer_fresh_ops', 'class_loader_closer_repeat_same', 'class_loader_closer_no_extra']

EXPECTED_EXPRS = ['    public static void close(ClassLoader loader) throws Exception{', '        if(loader instanceof URLClassLoader u){', '            u.close();']

INPUT_SYMBOLS = ['source_class_loader_closer_close_state_input.loader', 'source_class_loader_closer_close_state_result.ops']


class C08ClassLoaderCloserCloseTests(unittest.TestCase):
    def test_c08_class_loader_closer_close_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ClassLoaderCloser.close(ClassLoader)', ledger['N2768']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2768']['source_symbols'])
        self.assertIn('SourceModsState.source_class_loader_closer_close_state', ledger['N2768']['godot_owner'])
        self.assertIn('/root/C08ClassLoaderCloserCloseProof', ledger['N2768']['runtime_proof'])
        for name in ['test_c08_class_loader_closer_close_registration', 'test_all_c08_class_loader_closer_close_input_evidence_is_exact', 'test_class_loader_closer_close_state', 'test_reference_graph_and_actual_c08_class_loader_closer_close']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2768']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_class_loader_closer_close_state'))
        self.assertTrue(ledger['N2768']['deferred_exprs'])

    def test_all_c08_class_loader_closer_close_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_class_loader_closer_close_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ClassLoaderCloser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2768']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_class_loader_closer_close_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_class_loader_closer_close_state(', state)
        self.assertLess(state.index("static func source_mod_class_loader_add_child_state("), state.index("static func source_class_loader_closer_close_state("))
        self.assertLess(state.index("static func source_class_loader_closer_close_state("), state.index("static func source_mods_get_mod_strings_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_class_loader_closer_close(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ClassLoaderCloserCloseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CLASS_LOADER_CLOSER_CLOSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
