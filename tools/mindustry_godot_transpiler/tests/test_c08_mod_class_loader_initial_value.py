import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModClassLoaderInitialValueProof.gd'

PROOF_KEYS = ['initial_value_false', 'initial_value_bool_type', 'initial_value_no_ops', 'initial_value_repeatable', 'initial_value_not_null', 'initial_value_registry', 'initial_value_owner', 'initial_value_deterministic']

EXPECTED_EXPRS = ['    private ThreadLocal<Boolean> inChild = new ThreadLocal<>(){', '        protected Boolean initialValue(){', '            return Boolean.FALSE;']

INPUT_SYMBOLS = ['source_mod_class_loader_initial_value_state_result.result', 'source_mod_class_loader_initial_value_state_result.ops']


class C08ModClassLoaderInitialValueTests(unittest.TestCase):
    def test_c08_mod_class_loader_initial_value_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ModClassLoader.initialValue()', ledger['N2823']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2823']['source_symbols'])
        self.assertIn('SourceModsState.source_mod_class_loader_initial_value_state', ledger['N2823']['godot_owner'])
        self.assertIn('/root/C08ModClassLoaderInitialValueProof', ledger['N2823']['runtime_proof'])
        for name in ['test_c08_mod_class_loader_initial_value_registration', 'test_all_c08_mod_class_loader_initial_value_input_evidence_is_exact', 'test_mod_class_loader_initial_value_state', 'test_reference_graph_and_actual_c08_mod_class_loader_initial_value']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2823']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_class_loader_initial_value_state'))
        self.assertTrue(ledger['N2823']['deferred_exprs'])

    def test_all_c08_mod_class_loader_initial_value_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_class_loader_initial_value_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ModClassLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2823']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_class_loader_initial_value_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_add_parse_listener_state('), state_text.index('static func source_mod_class_loader_initial_value_state('))
        self.assertLess(state_text.index('static func source_mod_class_loader_initial_value_state('), state_text.index('static func source_mod_class_loader_add_child_state('))
        self.assertIn('static func source_mod_class_loader_initial_value_state() -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_class_loader_initial_value(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModClassLoaderInitialValueProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_CLASS_LOADER_INITIAL_VALUE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
